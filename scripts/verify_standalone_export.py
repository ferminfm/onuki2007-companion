#!/usr/bin/env python3
"""Validate an exported standalone tree against the public file list and checksums."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from export_standalone import public_path, selected_paths


REQUIRED = {"LICENSE", "README.md", "REUSE_STATUS.md", "REPRODUCIBILITY.md", "Makefile", "main.tex", "docs/verification-index.md"}


def check_export(root: Path) -> None:
    metadata = root / ".standalone"
    manifest = json.loads(metadata.joinpath("file-manifest.json").read_text(encoding="utf-8"))
    expected = {item["path"]: item["sha256"] for item in manifest}
    missing = REQUIRED - set(expected)
    if missing:
        raise SystemExit("required files absent from export: " + ", ".join(sorted(missing)))
    for rel, digest in expected.items():
        if not public_path(rel):
            raise SystemExit(f"forbidden exported file: {rel}")
        path = root / rel
        if not path.is_file():
            raise SystemExit(f"missing exported file: {rel}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit(f"hash mismatch: {rel}")
    print(f"EXPORT_VERIFY_OK files={len(expected)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path)
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    if args.self_check:
        root = Path(__file__).resolve().parents[1]
        if (root / ".standalone/file-manifest.json").is_file():
            check_export(root)
        else:
            missing = REQUIRED - set(selected_paths(root))
            if missing:
                raise SystemExit("missing public files: " + ", ".join(sorted(missing)))
        print("EXPORT_SELF_CHECK_OK")
        return 0
    if args.export is None:
        parser.error("--export is required unless --self-check is selected")
    check_export(args.export)
    return 0


if __name__ == "__main__":
    sys.exit(main())
