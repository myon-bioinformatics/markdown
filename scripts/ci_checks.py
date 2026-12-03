"""Declarative CI entry points for markdown vendor, shared fixture, frontend, and follow-main checks."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _atomic_download(url: str, dest: Path) -> bytes:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".tmp")
    with urllib.request.urlopen(url, timeout=60) as response:
        data = response.read()
    tmp.write_bytes(data)
    tmp.replace(dest)
    return data


def cmd_verify_ghi(root: Path) -> int:
    """Verify vendored gh_identity.py loads under stdlib and exposes capabilities."""
    spec = importlib.util.spec_from_file_location("vendored_ghi", root / "vendor/gh_identity.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    assert hasattr(module, "capabilities")
    return 0


def cmd_fetch_xprobe(root: Path, ref: str) -> int:
    """Download xprobe.py from main (or specified ref) atomically into build/shared/xprobe.py."""
    url = f"https://raw.githubusercontent.com/myon-bioinformatics/xprobe/{ref}/xprobe.py"
    _atomic_download(url, root / "build/shared/xprobe.py")
    return 0


def cmd_fetch_ascii_artist(root: Path, commit: str, expected_blob: str) -> int:
    """Download ascii_artist.py at commit and verify its exact Git blob SHA-1."""
    url = f"https://raw.githubusercontent.com/myon-bioinformatics/ascii_artist/{commit}/ascii_artist.py"
    data = _atomic_download(url, root / "build/shared/ascii_artist.py")
    header = f"blob {len(data)}\0".encode("ascii")
    got_blob = hashlib.sha1(header + data).hexdigest()
    if got_blob != expected_blob:
        (root / "build/shared/ascii_artist.py").unlink(missing_ok=True)
        raise SystemExit(f"ascii_artist.py blob mismatch: expected {expected_blob}, got {got_blob}")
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
    result = subprocess.run(["uv", "run", "--locked", "pytest", "-q"], cwd=root, env=env)
    return result.returncode


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("verify-ghi", help="Verify vendor/gh_identity.py loads stdlib-only.")
    fx = sub.add_parser("fetch-xprobe", help="Fetch xprobe.py into build/shared/xprobe.py.")
    fx.add_argument("--ref", default=os.environ.get("XPROBE_COMMIT", "main"), help="Git ref in xprobe.")
    fa = sub.add_parser("fetch-ascii-artist", help="Fetch and blob-verify ascii_artist.py.")
    fa.add_argument("--commit", default=os.environ.get("ASCII_ARTIST_COMMIT", ""), help="Source commit SHA.")
    fa.add_argument("--blob", default=os.environ.get("ASCII_ARTIST_BLOB", ""), help="Expected Git blob SHA-1.")
    sub.add_parser("frontend-env", help="Verify gradio, streamlit, and curl are available.")
    fm = sub.add_parser("follow-main-check", help="Fetch xprobe.py and run locked pytest.")
    fm.add_argument("--ref", default="main", help="Git ref in xprobe.")
    args = parser.parse_args(argv)
    if args.command == "verify-ghi":
        return cmd_verify_ghi(ROOT)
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
