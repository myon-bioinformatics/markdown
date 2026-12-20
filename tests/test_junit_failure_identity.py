"""Real Markdown producer failures through the pinned shared JUnit importer."""

from __future__ import annotations

import json, os, shutil, subprocess
from pathlib import Path

import pytest

import xprobe
from xml_structure import parse_xml_element


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("junit", [False, True])
def test_real_child_failure_evidence(tmp_path, junit):
    """Domain integration; generic classification/receipt coverage lives in xprobe."""
    (tmp_path / "test_markdown_producer.py").write_text('''import sys
import pytest
import markdown as md

# Dummy privacy sentinels only; no real credentials or user data.
@pytest.mark.parametrize("expected", ["SECRET_PARAM_ONE", "SECRET_PARAM_TWO"])
def test_bold_wrong_expectation(expected):
    print("SECRET_STDOUT")
    print("SECRET_STDERR", file=sys.stderr)
    assert md.bold("text") == expected, "SECRET_MESSAGE"

@pytest.fixture
def wrong_setup():
    assert md.heading("Title") == "SECRET_SETUP"

def test_setup(wrong_setup): pass

def test_pass():
    assert md.bold("text") == "**text**"

@pytest.mark.skip(reason="SECRET_SKIP")
def test_skip(): pass
''', encoding="utf-8")
    env = dict(os.environ, PYTHONPATH=str(ROOT), PYTEST_DISABLE_PLUGIN_AUTOLOAD="1")
    env.pop("PYTEST_ADDOPTS", None)
    command = ["uv", "run", "--project", str(ROOT), "pytest", "-q"]
    if junit:
        command += ["--junitxml=junit.xml", "-o", "junit_logging=all"]
    result = subprocess.run(command, cwd=tmp_path, env=env, capture_output=True,
                            text=True, timeout=30)
    directory = None
    destination = os.environ.get("FAILURE_EVIDENCE_DIR") if junit else None
    if destination:
        directory = Path(destination)
        directory.mkdir(parents=True)  # Reject reuse rather than mix old evidence.
        (directory / "child-exit.json").write_text(
            json.dumps({"returncode": result.returncode}) + "\n", encoding="utf-8")
        if (tmp_path / "junit.xml").exists():
            shutil.copyfile(tmp_path / "junit.xml", directory / "junit.xml")
    if junit:
        raw = (tmp_path / "junit.xml").read_bytes()
        xml = raw.decode("utf-8")  # Only the original redaction-sentinel assertions need text.
        report = xprobe.cases_from_junit(
            parse_xml_element(raw), repository="myon-bioinformatics/markdown",
            commit_sha=None, report_id="controlled-child")
        compact = xprobe.corpus_to_json(report["cases"], jsonl=True)
        if directory is not None:
            (directory / "failures.jsonl").write_text(compact, encoding="utf-8")
        assert report["truncated"] is False
        assert sorted((r["value"]["test"], r["value"]["kind"]) for r in report["cases"]) == [
            ("test_bold_wrong_expectation", "failure"),
            ("test_bold_wrong_expectation", "failure"),
            ("test_setup", "error")]
        assert all(r["context"]["commit_sha"] is None for r in report["cases"])
        assert all(token in xml for token in (
            "SECRET_PARAM_ONE", "SECRET_PARAM_TWO", "SECRET_MESSAGE",
            "SECRET_SETUP", "SECRET_STDOUT", "SECRET_STDERR"))
        assert "SECRET_" not in compact
        assert "Traceback" not in compact
    assert result.returncode == 1
    assert "2 failed, 1 passed, 1 skipped, 1 error" in result.stdout


@pytest.mark.parametrize("raw", [b"<testsuite>", b"<!DOCTYPE testsuite><testsuite/>"])
def test_junit_rejects_invalid_xml(raw):
    with pytest.raises(ValueError):
        parse_xml_element(raw)


def test_junit_rejects_legacy_string_input():
    with pytest.raises(TypeError, match="ElementTree root"):
        xprobe.cases_from_junit("<testsuite/>")


@pytest.mark.parametrize("wrong", ["blob", "sha256"])
def test_provider_verification_is_all_before_publication(tmp_path, monkeypatch, wrong):
    import hashlib
    from scripts import ci_checks

    payloads = {"xprobe.py": b"first provider", "ironlib/xml_structure.py": b"second provider"}
    providers = []
    for path, data in payloads.items():
        providers.append(("owner/repo", "a" * 40, path,
                          ci_checks._ghi.git_blob_sha(data), hashlib.sha256(data).hexdigest()))
    row = list(providers[-1])
    row[3 if wrong == "blob" else 4] = "0" * len(row[3 if wrong == "blob" else 4])
    providers[-1] = tuple(row)
    monkeypatch.setattr(ci_checks, "JUNIT_PROVIDERS", tuple(providers))
    monkeypatch.setattr(ci_checks._ghi, "public_github_raw_bytes",
                        lambda repository, path, commit: payloads[path])
    with pytest.raises(ValueError, match="provider identity mismatch"):
        ci_checks.cmd_fetch_junit_providers(tmp_path)
    assert not (tmp_path / "build/shared").exists()


def test_provider_staging_uses_declared_paths_only(tmp_path, monkeypatch):
    import hashlib
    from scripts import ci_checks

    payloads = {"xprobe.py": b"first provider", "ironlib/xml_structure.py": b"second provider"}
    providers = tuple(("owner/repo", "a" * 40, path,
                       ci_checks._ghi.git_blob_sha(data), hashlib.sha256(data).hexdigest())
                      for path, data in payloads.items())
    monkeypatch.setattr(ci_checks, "JUNIT_PROVIDERS", providers)
    monkeypatch.setattr(ci_checks._ghi, "public_github_raw_bytes",
                        lambda repository, path, commit: payloads[path])
    monkeypatch.chdir(tmp_path)
    for root in (tmp_path / "baseline", tmp_path / "relocated tree"):
        assert ci_checks.cmd_fetch_junit_providers(root) == 0
        shared = root / "build/shared"
        assert {p.name: p.read_bytes() for p in shared.iterdir()} == {
            Path(path).name: data for path, data in payloads.items()
        }


@pytest.mark.parametrize("install_code,expected,ran_pytest", [(0, 0, True), (7, 7, False), (None, 1, False)])
def test_follow_main_check_installs_the_js_mirror_before_pytest(tmp_path, monkeypatch, install_code, expected, ran_pytest):
    # The candidate that follow-main pushes rewrites AGENTS.md, which the JS mirror tests read:
    # the check installs the mirror with the push CI's own command, and never tests without it.
    import types
    from scripts import ci_checks

    calls = []

    def run_command(command, **kwargs):
        calls.append((command.argv, kwargs))
        return types.SimpleNamespace(returncode=install_code if command.argv[0] == "npm" else 0)

    monkeypatch.setattr(ci_checks, "cmd_fetch_junit_providers", lambda root: 0)
    monkeypatch.setattr(ci_checks._cli_args, "run_command", run_command)
    assert ci_checks.cmd_follow_main_check(tmp_path) == expected
    install, install_kwargs = calls[0]
    ci = (Path(__file__).resolve().parents[1] / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert f"run: {' '.join(install)}\n" in ci
    assert install_kwargs["cwd"] == tmp_path
    assert [argv[0] for argv, _ in calls] == (["npm", "uv"] if ran_pytest else ["npm"])
    if ran_pytest:
        # Without --junitxml the pytest command is unchanged; with it, the candidate's report is the only addition.
        plain = calls[-1][0]
        assert not any(arg.startswith("--junitxml") for arg in plain)
        assert ci_checks.cmd_follow_main_check(tmp_path, "out dir/follow-main-junit.xml") == expected
        assert list(calls[-1][0]) == [*plain, "--junitxml=out dir/follow-main-junit.xml"]
