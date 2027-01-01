#!/usr/bin/env python3

import argparse
import gzip
import re
import subprocess
from pathlib import Path


def git_revision(root: Path) -> str:
    try:
        return subprocess.check_output(
            ["git", "describe", "--always", "--dirty"],
            cwd=root,
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (subprocess.CalledProcessError, OSError):
        return "unknown"


def create_embedded_files(data_dir: Path, output_file: Path) -> None:
    header = ["#pragma once", "#include <Arduino.h>", ""]
    for path in sorted(data_dir.rglob("*")):
        if not path.is_file() or path.suffix in {".gz", ".br"}:
            continue

        relative_path = path.relative_to(data_dir).as_posix()
        symbol = re.sub(r"[^A-Za-z0-9_]", "_", relative_path)
        content = path.read_bytes()
        compressed = gzip.compress(content, compresslevel=9, mtime=0)
        header.append(f"// {relative_path} ({len(content)} -> {len(compressed)} bytes)")
        header.append(f"const uint8_t {symbol}_gz[] PROGMEM = {{")
        for offset in range(0, len(compressed), 16):
            chunk = compressed[offset : offset + 16]
            header.append("  " + ", ".join(f"0x{byte:02x}" for byte in chunk) + ",")
        header.extend(["};", f"const size_t {symbol}_gz_len = {len(compressed)};", ""])

    output_file.write_text("\n".join(header), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    args.output.mkdir(parents=True, exist_ok=True)
    revision = git_revision(args.root)
    (args.output / "gitrevision.h").write_text(
        "#pragma once\n"
        f'constexpr const char gitRevision[] = "Git-revision: {revision}";\n'
        f'constexpr const char gitRevShort[] = "{revision}";\n',
        encoding="utf-8",
    )
    create_embedded_files(args.root / "data/web", args.output / "embedded_files.h")


if __name__ == "__main__":
    main()
