"""Declarative CI entry points for shared fixture, frontend, and follow-main checks."""

from __future__ import annotations

import argparse
import importlib.util
import hashlib
import os
import shutil
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.markdown_support import cli_args as _cli_args

_ghi = _cli_args.load_vendored("markdown_ci_gh_identity", ROOT / "vendor/gh_identity.py")


def _write_atomic(dest: Path, data: bytes) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".tmp")
    tmp.write_bytes(data)
    tmp.replace(dest)


# Integration-tested provider revisions, identical to ascii_artist #186.
JUNIT_PROVIDERS = (
    ("myon-bioinformatics/xprobe", "48d62fcb7c70ecd65c1969a68b47ed1e9b5895ee",
     "xprobe.py", "2fba6ad7c52d1eb212656c8c853fb82da62fdb43",
     "efd9b1a9011b4d88605b6b18709dbad7f6934ac1b0d737c6150f19db333ce786"),
    ("myon-bioinformatics/Ironmate", "4ca3375af160158f8636cf2e28db3c97555f6fdd",
     "ironlib/xml_structure.py", "f17b1941925ec7d6e5643da3c60a3489486059ca",
     "a884d54b700861f7eaa3a31f9cc3e60c67e31d282635940a125cd0e28309a6d5"),
)


def cmd_fetch_junit_providers(root: Path) -> int:
    """Verify both immutable test providers before publishing either file."""
    verified = {}
    for repository, commit, source, blob, digest in JUNIT_PROVIDERS:
        data = _ghi.public_github_raw_bytes(repository, source, commit)
        if _ghi.git_blob_sha(data) != blob or hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"provider identity mismatch: {repository}@{commit}:{source}")
        verified[Path(source).name] = data
    for name, data in verified.items():
        _write_atomic(root / "build/shared" / name, data)
    return 0


def cmd_fetch_ascii_artist(root: Path, commit: str, expected_blob: str) -> int:
    """Download ascii_artist.py at commit and verify its exact Git blob SHA-1."""
    data = _ghi.public_github_raw_bytes("myon-bioinformatics/ascii_artist", "ascii_artist.py", commit)
    got_blob = _ghi.git_blob_sha(data)
    if got_blob != expected_blob:
        raise SystemExit(f"ascii_artist.py blob mismatch: expected {expected_blob}, got {got_blob}")
    _write_atomic(root / "build/shared/ascii_artist.py", data)
    return 0


def cmd_frontend_env() -> int:
    """Verify combined gradio/streamlit dependencies and curl are present without browser execution."""
    for framework in ("gradio", "streamlit"):
        assert importlib.util.find_spec(framework) is not None, f"missing {framework}"
    assert shutil.which("curl"), "curl is required; do not silently skip HTTP tests"
    return 0


# The existing browser-free frontend slice: exactly these JUnit identities, each passing once.
FRONTEND_TESTS = {
    "gradio": {
        ("tests.frontend.test_gradio", "test_gradio_curl_matches_direct_call"),
        ("tests.frontend.test_gradio", "test_gradio_curl_empty_input_matches_direct_call"),
        ("tests.frontend.test_gradio", "test_gradio_api_matches_direct_call"),
        ("tests.frontend.test_gradio", "test_gradio_api_empty_input_matches_direct_call"),
    },
    "streamlit": {
        ("tests.frontend.test_streamlit", "test_streamlit_curl_health_and_index"),
        ("tests.frontend.test_streamlit", "test_streamlit_default_fixture_metrics"),
        ("tests.frontend.test_streamlit", "test_streamlit_editing_source_updates_metrics"),
    },
}


def cmd_frontend_slice(frontend: str, path: Path) -> int:
    """Fail closed unless the frontend slice's JUnit report is complete, with zero skips, failures and errors."""
    root = ET.parse(path).getroot()
    cases = root.findall(".//testcase")
    identities = Counter((c.get("classname"), c.get("name")) for c in cases)
    selected = set.union(*FRONTEND_TESTS.values()) if frontend == "all" else FRONTEND_TESTS[frontend]
    expected = Counter({identity: 1 for identity in selected})
    if identities != expected:
        raise ValueError(f"Incomplete or unexpected {frontend} test identities: {identities}")
    if any(root.find(f".//{tag}") is not None for tag in ("skipped", "failure", "error")):
        raise ValueError("Frontend slice must have zero skips, failures, and errors")
    print(f"{frontend}: {len(cases)} expected tests passed, zero skips")
    return 0


def cmd_follow_main_check(root: Path, junitxml: str = "") -> int:
    """Stage fixed JUnit providers and the JS mirror, then run locked pytest for the current checkout."""
    cmd_fetch_junit_providers(root)
    # follow-main rewrites AGENTS.md, which the JS mirror reads: install it so those tests run, not skip.
    mirror = _cli_args.run_command(
        _cli_args.Command(["npm", "ci", "--prefix", "tests/mirror", "--no-audit", "--no-fund"]),
        cwd=root,
        capture=False,
    )
    if mirror.returncode != 0:
        return int(mirror.returncode if mirror.returncode is not None else 1)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(root / "build/shared")
    res = _cli_args.run_command(
        # The candidate's JUnit names a failing test without opening the job log (reusable follow-main junit-report).
        _cli_args.Command(["uv", "run", "--locked", "pytest", "-q", *([f"--junitxml={junitxml}"] if junitxml else [])]),
        cwd=root,
        env=env,
        capture=False,
    )
    return int(res.returncode if res.returncode is not None else 1)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("fetch-junit-providers", help="Stage verified fixed JUnit test providers.")
    fa = sub.add_parser("fetch-ascii-artist", help="Fetch and blob-verify ascii_artist.py.")
    fa.add_argument("--commit", default=os.environ.get("ASCII_ARTIST_COMMIT", ""), help="Source commit SHA.")
    fa.add_argument("--blob", default=os.environ.get("ASCII_ARTIST_BLOB", ""), help="Expected Git blob SHA-1.")
    sub.add_parser("frontend-env", help="Verify gradio, streamlit, and curl are available.")
    fs = sub.add_parser("frontend-slice", help="Require the complete browser-free frontend JUnit slice.")
    fs.add_argument("frontend", choices=(*FRONTEND_TESTS, "all"))
    fs.add_argument("junit", type=Path)
    fm = sub.add_parser("follow-main-check", help="Stage fixed JUnit providers and the JS mirror, then run locked pytest.")
    fm.add_argument("--junitxml", default="", help="Write the candidate's JUnit report to this path.")
    args = parser.parse_args(argv)
    if args.command == "fetch-junit-providers":
        return cmd_fetch_junit_providers(ROOT)
    if args.command == "fetch-ascii-artist":
        return cmd_fetch_ascii_artist(ROOT, args.commit, args.blob)
    if args.command == "frontend-env":
        return cmd_frontend_env()
    if args.command == "frontend-slice":
        return cmd_frontend_slice(args.frontend, args.junit)
    if args.command == "follow-main-check":
        return cmd_follow_main_check(ROOT, args.junitxml)
    raise SystemExit(2)


if __name__ == "__main__":
    raise SystemExit(main())
