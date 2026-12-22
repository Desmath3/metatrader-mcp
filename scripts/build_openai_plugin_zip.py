#!/usr/bin/env python3
"""Build the minimal ZIP used for an OpenAI plugin upload.

The repository also contains examples, source and directory metadata that do
not belong inside the uploaded plugin package. This script copies only the
portable plugin manifest, MCP declaration, onboarding skill, license and icon
into a ZIP whose root contains ``plugin.json``.
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    "plugin.json",
    "mcp.json",
    "LICENSE",
    "assets/tickwire-icon.svg",
    "skills/tickwire-metatrader/SKILL.md",
]


def build_zip(output: Path) -> Path:
    plugin = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    version = plugin.get("version", "0.0.0")
    output = output.expanduser().resolve()
    if output.is_dir() or output.suffix.lower() != ".zip":
        output = output / f"tickwire-metatrader-openai-plugin-{version}.zip"
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for name in FILES:
            zf.write(ROOT / name, arcname=name)
    return output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=ROOT / "dist" / "openai",
                        help="output ZIP path or directory")
    args = parser.parse_args(argv)
    out = build_zip(args.output)
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
