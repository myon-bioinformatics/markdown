"""🚢 Fleet contracts through the parent's shared checks (vendor/fleet_check.py): vendor lock bytes and sources,
parent workflow pins, SHA-pinned actions, CI Python setup order and the benchmark -O guard."""
from pathlib import Path
import json, re, unittest

import pytest


from scripts.markdown_support import cli_args


fleet = cli_args.load_vendored("markdown_fleet_check", Path(__file__).resolve().parents[1] / "vendor/fleet_check.py")

ROOT = fleet.repo_root(__file__)
PARENT_WORKFLOW_PIN = "main"  # 🔁 own sources follow main (2026-11-28)
VENDOR_TOOL_PIN = "main"  # 🔁 own sources follow main (2026-11-28)
ACCEPTED = {"vendor/fleet_check.py"}  # 🔁 locked destinations; they follow main
# Runtime/diagnostics tools, the fleet checker, and their recorded licenses.
# The retired Ironmate tool's retained license is explicit provenance policy.
REQUIRED_BINDINGS = {
    "vendor/gh_identity.py": ("myon-bioinformatics/gh_identity", "gh_identity.py"),
    "vendor/gh_identity-LICENSE": ("myon-bioinformatics/gh_identity", "LICENSE"),
    "vendor/myon-bioinformatics-LICENSE": (fleet.PARENT, "LICENSE"),
    "vendor/Ironmate-LICENSE": ("myon-bioinformatics/Ironmate", "LICENSE"),
    "vendor/MAKIMONO-LICENSE": ("myon-bioinformatics/MAKIMONO", "LICENSE"),
    "vendor/github_public_resolver.py": ("myon-bioinformatics/MAKIMONO", "makimonolib/github_public_resolver.py"),
    "vendor/fleet_check.py": (fleet.PARENT, "tools/fleet_check.py"),
    # 🔁 the portfolio's rich Markdown page is the upstream of this fixture (no LICENSE file there to record)
    "tests/fixtures/rich-markdown.md": ("myon-bioinformatics/myon-bioinformatics.github.io", "docs/handbook.md"),
}


# ═══ · vendor lock ═══════════════════════════════════════════════════════════════════════════════════════
# The shared checker validates every row's pinned ref and bytes. This
# consumer separately requires its named source and license bindings.

def _check_vendor_contract(root):
    raw_rows = json.loads((root / "vendor.lock.json").read_text(encoding="utf-8"))["files"]
    assert len({row["destination"].casefold() for row in raw_rows}) == len(raw_rows), "duplicate vendor lock destination"
    rows = fleet.check_lock(root)
    for where, origin in REQUIRED_BINDINGS.items():
        assert where in rows, f"missing required vendor binding: {where}"
        assert (rows[where]["repository"], rows[where]["source"]) == origin, f"wrong vendor binding: {where}"
    for where in ACCEPTED:  # 🔁 they follow main; check_lock already matched the bytes
        assert rows[where]["ref"] == "main", f"vendor row does not follow main: {where}"


def test_vendor_lock_matches_checked_in_bytes_and_sources():
    _check_vendor_contract(ROOT)

def test_every_vendor_locked_destination_is_text_pinned():
    # 🪟 A Windows checkout must not CRLF-rewrite a digest-pinned vendor copy:
    # every vendor.lock.json destination is covered by a `-text` rule in
    # .gitattributes, the ones outside vendor/ included.
    import fnmatch
    rules = [line.split() for line in (ROOT / ".gitattributes").read_text(encoding="utf-8").splitlines()
             if line.strip() and not line.startswith("#")]
    patterns = [pattern for pattern, *attrs in rules if "-text" in attrs]
    destinations = [entry["destination"] for entry in
                    json.loads((ROOT / "vendor.lock.json").read_text(encoding="utf-8"))["files"]]
    uncovered = [path for path in destinations
                 if not any(fnmatch.fnmatch(path, pattern)
                            or fnmatch.fnmatch(path, pattern.removesuffix("/**") + "/*")
                            for pattern in patterns)]
    assert uncovered == [], uncovered


@pytest.mark.parametrize(("change", "error"), [
    ("extra", None),
    ("missing", "missing required vendor binding"),
    ("repointed", "wrong vendor binding"),
    ("duplicate", "duplicate vendor lock destination"),
    ("casefold-duplicate", "duplicate vendor lock destination"),
    ("drift", "vendor/extra-LICENSE"),
])
def test_vendor_bindings_are_required_without_freezing_the_inventory(tmp_path, change, error):
    data = json.loads((ROOT / "vendor.lock.json").read_text(encoding="utf-8"))
    rows = data["files"]
    license_path = "vendor/MAKIMONO-LICENSE"
    original = next(row for row in rows if row["destination"] == license_path)
    if change == "missing":
        rows.remove(original)
    elif change == "repointed":
        original["source"] = "NOTICE"
    elif change in ("duplicate", "casefold-duplicate"):
        duplicate = original.copy()
        if change == "casefold-duplicate":
            duplicate["destination"] = "vendor/MAKIMONO-license"
        rows.append(duplicate)
    elif change in ("extra", "drift"):
        # A second valid destination from an already named repository used to fail.
        rows.append(dict(original, destination="vendor/extra-LICENSE"))
    for row in rows:
        path = row["destination"]
        source = license_path if path in ("vendor/extra-LICENSE", "vendor/MAKIMONO-license") else path
        body = (ROOT / source).read_bytes()
        target = tmp_path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(body + b"drift" if change == "drift" and path == "vendor/extra-LICENSE" else body)
    (tmp_path / "vendor.lock.json").write_text(json.dumps(data), encoding="utf-8")
    if error is None:
        _check_vendor_contract(tmp_path)
    else:
        with pytest.raises(AssertionError, match=error):
            _check_vendor_contract(tmp_path)


# ═══ · parent workflow pins ══════════════════════════════════════════════════════════════════════════════
# Local rollout contract; adopted vendor locks are deliberately independent.

def test_parent_workflow_references_use_reviewed_rollout_commit():
    pins = fleet.parent_refs(ROOT, skip=(".vendor-sync-tools",))
    vendor_tool_pins = fleet.parent_refs(ROOT, only=(".vendor-sync-tools",))
    assert pins, "shared parent references must remain observable"
    assert set(pins) == {PARENT_WORKFLOW_PIN}, pins
    assert vendor_tool_pins and set(vendor_tool_pins) == {VENDOR_TOOL_PIN}, vendor_tool_pins


def test_every_action_is_pinned_by_full_sha_with_a_version_comment():
    assert fleet.check_actions(ROOT), "workflow actions must remain observable"


@pytest.mark.parametrize("quote", ["", "'", '"'])
@pytest.mark.parametrize("target", ["uses", "checkout", "vendor"])
@pytest.mark.parametrize("reference", ["reviewed", "27dedd9651efc816fa88d8922adb5f242725df69", "9e3da7a"])  # 🔁 a fixed commit is no longer the reviewed ref
def test_reference_detection_preserves_quotes_and_rejects_unreviewed_pins(
    tmp_path, monkeypatch, quote, target, reference
):
    workflows = tmp_path / ".github/workflows"
    workflows.mkdir(parents=True)
    # Keep valid references present so ignoring a quoted bad reference cannot pass.
    (workflows / "baseline.yml").write_text(
        f"  uses: {fleet.PARENT}/.github/workflows/ci.yml@{PARENT_WORKFLOW_PIN}\n"
        f"  repository: {fleet.PARENT}\n"
        f"  ref: {VENDOR_TOOL_PIN}\n"
        "  path: .vendor-sync-tools\n", encoding="utf-8"
    )
    pin = VENDOR_TOOL_PIN if target == "vendor" else PARENT_WORKFLOW_PIN
    ref = pin if reference == "reviewed" else reference
    if target == "uses":
        candidate = f"  uses: {quote}{fleet.PARENT}/.github/workflows/ci.yml@{ref}{quote}\n"
    else:
        path = ".vendor-sync-tools" if target == "vendor" else ".parent-workflows"
        candidate = (
            f"  repository: {quote}{fleet.PARENT}{quote}\n"
            f"  ref: {quote}{ref}{quote}\n"
            f"  path: {quote}{path}{quote}\n"
        )
    (workflows / "candidate.yml").write_text(candidate, encoding="utf-8")
    monkeypatch.setitem(globals(), "ROOT", tmp_path)
    if reference == "reviewed":
        test_parent_workflow_references_use_reviewed_rollout_commit()
    else:
        with pytest.raises(AssertionError):
            test_parent_workflow_references_use_reviewed_rollout_commit()


# ═══ · ci python setup ═══════════════════════════════════════════════════════════════════════════════════
# Stdlib-only contracts for CI Python selection and preserved baselines.

SETUP_UV = "astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951"
JOBS = {
    "ci.yml": {
        "resolve-vendor": "3.15",
        "test": "${{ matrix.python-version }}",
        "frontend-mock-pytest-latest": "3.15",
        "vendor-locked": "${{ matrix.python-version }}"
    }
}
EXPECTED_REPORTS = [
    "junit-py3.15/pytest-3.15.xml",
    "junit-frontend-all/frontend-all.xml"
]


class CiPythonSetupTests(unittest.TestCase):
    def test_contract_inventory_matches_all_python_setup_jobs(self):
        # Fail for stale workflow/job entries as well as newly untested jobs.
        actual = set()
        for path in sorted((ROOT / ".github/workflows").iterdir()):
            if path.suffix not in {".yml", ".yaml"}:
                continue
            text = path.read_text(encoding="utf-8")
            for name in re.findall(r"(?m)^  ([\w-]+):$", text):
                if "uses: astral-sh/setup-uv@" in fleet.workflow_job(ROOT, name, path.name):
                    actual.add((path.name, name))
        expected = {(workflow, name) for workflow, jobs in JOBS.items() for name in jobs}
        self.assertEqual(actual, expected)

    def test_selected_python_is_ready_before_any_python_or_uv_command(self):
        for workflow, jobs in JOBS.items():
            for name, version in jobs.items():
                with self.subTest(workflow=workflow, job=name):
                    fleet.workflow_job(ROOT, name, workflow, setup=SETUP_UV, inputs=(
                        'version: "latest"',
                        f'python-version: "{version}"',
                        "activate-environment: true",
                        "enable-cache: true",
                        "save-cache: ${{ github.event_name == 'push' && github.ref == 'refs/heads/main' }}",  # only main writes
                        "prune-cache: true",
                    ))

    def test_compatibility_matrix_and_required_report_identities_are_preserved(self):
        text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        self.assertIn("python-version: [\"3.15\"]", text)
        match = re.search(r"expected-reports: '([^']+)'", fleet.workflow_job(ROOT, "failure-identity"))
        self.assertIsNotNone(match)
        self.assertEqual(json.loads(match.group(1)), EXPECTED_REPORTS)
        # Each expected report is uploaded, even on failure, by a job the collector waits for;
        # the locked baseline keeps its own locked- name outside the collector's junit-* pattern.
        collector = fleet.workflow_job(ROOT, "failure-identity")
        self.assertIn('artifact-pattern: "junit-*"', collector)
        frontend = fleet.workflow_job(ROOT, "frontend-mock-pytest-latest")
        self.assertRegex(frontend, r"if: always\(\)\n(?:.*\n)*?\s+name: junit-frontend-all\n\s+path: build/junit/frontend-all\.xml\n\s+if-no-files-found: error")
        self.assertIn("frontend-mock-pytest-latest", re.search(r"needs: \[([^\]]+)\]", collector).group(1))
        self.assertNotIn("name: junit-", fleet.workflow_job(ROOT, "vendor-locked"))

    def test_locked_baseline_and_runtime_floor_are_preserved(self):
        locked = fleet.workflow_job(ROOT, "vendor-locked")
        self.assertRegex(locked, r"python-version:\s*\n\s*- '3\.15'")
        # the suite runs once, in `test`, against the same checked lock; the baseline only recreates and loads
        self.assertNotIn("pytest", locked)
        self.assertIn("vendor_sync.py recreate --manifest vendor.lock.json", locked)
        self.assertIn("independent `vendor-locked` job on Python 3.15", (ROOT / "docs/vendor-automation.md").read_text(encoding="utf-8"))


# ═══ · benchmark optimization guard ══════════════════════════════════════════════════════════════════════
# Fault-injection checks do not require a historical git checkout.

class BenchmarkGuardTests(unittest.TestCase):
    def test_scanner_and_toc_mismatches_stop_optimized_execution(self):
        for attribute, replacement, diagnostic in (
            ('_scan_lines', 'lambda lines: []', 'scanner field mismatch'),
            ('table_of_contents', 'lambda content: object()', 'table of contents mismatch'),
        ):
            patch = f"""import markdown
reference = types.ModuleType('guard_reference')
reference._scan_lines = markdown._scan_lines
reference.table_of_contents = markdown.table_of_contents
sys.modules['guard_reference'] = reference
g['subprocess'].check_output = lambda *a, **kw: b'from guard_reference import _scan_lines, table_of_contents'
markdown.{attribute} = {replacement}"""
            with self.subTest(attribute=attribute):
                result = fleet.run_main(ROOT, 'scripts/benchmark_scanned_lines.py', patch, optimized=True, timeout=30)
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertIn(diagnostic, result.stderr)
                self.assertEqual(result.stdout, '')


# 🧰 Scripts: 📝 each one describes itself and ⌨️ one that reads sys.argv declares its arguments (argparse /
# cli_args). Read with ast, never run; the portfolio's script catalog reads the same facts.

class ScriptsDescribeThemselves(unittest.TestCase):
    def test_every_script_has_a_description_and_declared_arguments(self):
        fleet.check_scripts(fleet.repo_root(__file__))

    def test_pull_request_ci_stays_quick(self):
        # ⏱ push limited to branches, superseded PR runs cancelled, every job timed (fleet_check.check_ci)
        fleet.check_ci(fleet.repo_root(__file__))

    def test_root_scripts_import_only_the_standard_library(self):
        fleet.check_imports(fleet.repo_root(__file__), "*.py")

    def test_no_top_level_vendor_package_imports(self):
        # 📦 vendored modules load by path under a repo-unique name (cli_args README: Loading a vendored copy)
        self.assertEqual(fleet.check_no_vendor_package_imports(ROOT), [])


def test_shared_failure_handoff_declarations():
    # Repository-specific expectations using the existing shared job reader.
    job = fleet.workflow_job(ROOT, "failure-identity")
    assert "    needs: [changes, resolve-vendor, test, frontend-mock-pytest-latest, vendor-locked, actionlint, python-result-parity]" in job
    assert "    if: ${{ !cancelled() && (needs.changes.outputs.product_changed == 'true' || contains(needs.*.result, 'failure')) }}" in job
    assert "      producer-failed: ${{ contains(needs.*.result, 'failure') }}" in job
    assert "      contents: read" in job
    assert "      actions: read" in job
    log_handoff = fleet.workflow_job(ROOT, "runtime-log-handoff")
    assert "needs: [runtime, follow-main]" in log_handoff
    assert "if: ${{ !cancelled() && contains(needs.*.result, 'failure') }}" in log_handoff
    assert "producer-failed: ${{ contains(needs.*.result, 'failure') }}" in log_handoff
    assert "log-only: true" in log_handoff
    assert "expected-reports: '[]'" in log_handoff


def test_actionlint_is_consolidated_in_ci():
    lint = fleet.workflow_job(ROOT, "actionlint", "ci.yml")
    assert "needs: changes" in lint
    assert "needs.changes.result != 'success'" in lint
    assert "needs.changes.outputs.workflow_changed != 'false'" in lint
    assert "reusable-actionlint.yml@main" in lint
    assert "enforce-rfp: true" in lint
    assert "contents: read" in lint
    assert ": write" not in lint
    assert "github.event_name != 'schedule'" in lint


def test_ci_and_tests_share_locked_loader_provider():
    from scripts import ci_checks, markdown_repository_diagnostics as diagnostics
    assert ci_checks._cli_args is cli_args
    assert diagnostics.GH_IDENTITY is ci_checks._ghi
    assert diagnostics.RESOLVER is cli_args.load_vendored(
        "markdown_vendor_github_public_resolver", ROOT / "vendor/github_public_resolver.py")
    assert "_load_vendor" not in vars(diagnostics)
    assert cli_args.load_vendored("markdown_fleet_check", Path(__file__).resolve().parents[1] / "vendor/fleet_check.py") is fleet
    assert "_load_vendored" not in vars(ci_checks)
