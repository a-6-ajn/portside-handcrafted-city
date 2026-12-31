#!/usr/bin/env python3
"""Restore full TypeScript/Python source tree from bundles/*.tar.gz.b64 in this repository.

Usage: python3 restore_source.py
Safe against path traversal and link entries.
"""
import base64
import io
import pathlib
import tarfile

ROOT = pathlib.Path(__file__).resolve().parent
BUNDLES = [
    "01-blueprints.tar.gz.b64",
    "02-builder.tar.gz.b64",
    "03-simulation.tar.gz.b64",
    "04-shell.tar.gz.b64",
    "05-scripts.tar.gz.b64",
]


def main() -> None:
    restored = 0
    for name in BUNDLES:
        src = ROOT / "bundles" / name
        if not src.exists():
            raise SystemExit(f"Missing bundle: {src}")
        raw = base64.b64decode("".join(src.read_text(encoding="ascii").split()))
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as tf:
            members = tf.getmembers()
            for m in members:
                dest = (ROOT / m.name).resolve()
                if ROOT not in dest.parents and dest != ROOT:
                    raise SystemExit(f"Unsafe path in archive: {m.name}")
                if m.issym() or m.islnk():
                    raise SystemExit(f"Links are not allowed: {m.name}")
            tf.extractall(ROOT, members=members, filter="data")
            restored += len(members)
    print(f"Restored {restored} source entries. Run: npm install && npm run dev")


if __name__ == "__main__":
    main()
