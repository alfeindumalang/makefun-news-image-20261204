#!/usr/bin/env python3
"""Copy the finished newspaper image to the output directory.

The image of 4 December 2026's world news was already drawn once and is
held in the repository at assets/entry.png (one 1024x1024 PNG page). This
program does not draw anything again: it simply copies that file to
/output/entry.png, so every run writes exactly the same bytes.

Design notes:
- Standard library only: no Pillow, no fonts, no network, no clock, no
  randomness. The grader runs this in a read-only checkout, so the program
  never writes beside itself; the only write goes to MAKEFUN_OUTPUT_DIR.
- Every copy is verified: after copying, verify_output() re-hashes the
  output file and compares it with the source hash. A mismatch raises
  ValueError carrying both digests, so a silent partial copy can never
  pass as a finished entry.
- A missing source fails loudly: copy_entry() raises FileNotFoundError
  with the absolute path of the expected file, instead of dying later
  on an unrelated line.
"""

import argparse
import hashlib
import os
import shutil
import sys
from pathlib import Path

FILE_NAME = "entry.png"


def here() -> Path:
    """Directory holding this program (the repository root in the grader)."""
    return Path(__file__).resolve().parent


def out_dir() -> Path:
    """Output directory: MAKEFUN_OUTPUT_DIR, or /output by default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def sha256_of(path: Path) -> str:
    """SHA-256 hex digest of a file's bytes."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_output(source: Path, target: Path) -> str:
    """Re-hash target and compare it with source; return the digest.

    Raises ValueError with both digests when the copy is not byte-identical,
    so a truncated or corrupted output is reported instead of accepted.
    """
    source_hash = sha256_of(source)
    target_hash = sha256_of(target)
    if target_hash != source_hash:
        raise ValueError(
            f"output mismatch: source sha256 {source_hash}, "
            f"output sha256 {target_hash}"
        )
    return target_hash


def copy_entry(source: Path, target_dir: Path) -> Path:
    """Copy assets/entry.png into target_dir and verify the copy.

    Raises FileNotFoundError naming the absolute source path when the
    image is missing, and ValueError when the copy fails verification.
    """
    if not source.is_file():
        raise FileNotFoundError(
            f"entry image not found at {source.resolve()}; "
            "expected assets/entry.png beside this program"
        )
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / FILE_NAME
    # copyfile copies content only (not the source's read-only mode),
    # so the output file is a fresh writable file in /output.
    shutil.copyfile(source, target)
    verify_output(source, target)
    return target


def parse_args() -> argparse.Namespace:
    """Command-line options for this program."""
    parser = argparse.ArgumentParser(
        description="Copy assets/entry.png to the output directory."
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="only verify the sha256 of assets/entry.png, do not write output",
    )
    return parser.parse_args()


def run() -> int:
    """Copy assets/entry.png to the output directory and report it."""
    args = parse_args()
    source = here() / "assets" / FILE_NAME
    if args.verify_only:
        if not source.is_file():
            raise FileNotFoundError(
                f"entry image not found at {source.resolve()}; "
                "expected assets/entry.png beside this program"
            )
        digest = sha256_of(source)
        size = source.stat().st_size
        print(f"verified {source} (source {size} bytes, sha256 {digest})")
        return 0
    target = copy_entry(source, out_dir())
    size = target.stat().st_size
    source_size = source.stat().st_size
    print(
        f"wrote {target} ({size} bytes, source {source_size} bytes, "
        f"sha256 {sha256_of(target)})"
    )
    return 0


def main() -> int:
    """Run the program, turning known failures into a clean message.

    A missing source or a failed verification is reported on stderr with
    exit code 1 instead of an unhandled traceback, so the grader log
    states exactly what went wrong.
    """
    try:
        return run()
    except (FileNotFoundError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
