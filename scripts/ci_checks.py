"""Declarative CI entry points for markdown vendor, shared fixture, frontend, and follow-main checks."""

from __future__ import annotations

import argparse
import importlib.util
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_vendored(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    if spec is None or spec.loader is None:
        raise ValueError(f"missing vendored module: {rel}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


_cli_args = _load_vendored("markdown_ci_cli_args", "vendor/cli_args.py")
_ghi = _load_vendored("markdown_ci_gh_identity", "vendor/gh_identity.py")


def _write_atomic(dest: Path, data: bytes) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".tmp")
    tmp.write_bytes(data)
    tmp.replace(dest)


def cmd_fetch_xprobe(root: Path, ref: str) -> int:
    """Download xprobe.py from main (or specified ref) atomically into build/shared/xprobe.py."""
    data = _ghi.public_github_raw_bytes("myon-bioinformatics/xprobe", "xprobe.py", ref)
    _write_atomic(root / "build/shared/xprobe.py", data)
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


def cmd_follow_main_check(root: Path, ref: str) -> int:
    """Fetch xprobe.py and run locked pytest suite with PYTHONPATH=build/shared."""
    cmd_fetch_xprobe(root, ref)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(root / "build/shared")
    res = _cli_args.run_command(
        _cli_args.Command(["uv", "run", "--locked", "pytest", "-q"]),
        cwd=root,
        env=env,
        capture=False,
    )
    return int(res.returncode if res.returncode is not None else 1)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    fx = sub.add_parser("fetch-xprobe", help="Fetch xprobe.py into build/shared/xprobe.py.")
    fx.add_argument("--ref", default=os.environ.get("XPROBE_COMMIT", "main"), help="Git ref in xprobe.")
    fa = sub.add_parser("fetch-ascii-artist", help="Fetch and blob-verify ascii_artist.py.")
    fa.add_argument("--commit", default=os.environ.get("ASCII_ARTIST_COMMIT", ""), help="Source commit SHA.")
    fa.add_argument("--blob", default=os.environ.get("ASCII_ARTIST_BLOB", ""), help="Expected Git blob SHA-1.")
    sub.add_parser("frontend-env", help="Verify gradio, streamlit, and curl are available.")
    fm = sub.add_parser("follow-main-check", help="Fetch xprobe.py and run locked pytest.")
    fm.add_argument("--ref", default="main", help="Git ref in xprobe.")
    args = parser.parse_args(argv)
    if args.command == "fetch-xprobe":
        return cmd_fetch_xprobe(ROOT, args.ref)
    if args.command == "fetch-ascii-artist":
        return cmd_fetch_ascii_artist(ROOT, args.commit, args.blob)
    if args.command == "frontend-env":
        return cmd_frontend_env()
    if args.command == "follow-main-check":
        return cmd_follow_main_check(ROOT, args.ref)
    raise SystemExit(2)


if __name__ == "__main__":
    raise SystemExit(main())
