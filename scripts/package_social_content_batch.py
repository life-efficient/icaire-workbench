#!/usr/bin/env python3
"""Package one standardized ICAIRE social-content batch into a ZIP archive."""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path


REQUIRED_NAMES = {"README.md"}
SUPPORTED_VISUALS = {".png", ".jpg", ".jpeg", ".webp"}


def files_for_batch(batch_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(batch_dir.rglob("*")):
        if not path.is_file():
            continue
        relative_parts = path.relative_to(batch_dir).parts
        if any(part.startswith(".") for part in relative_parts):
            continue
        if "__MACOSX" in relative_parts:
            continue
        files.append(path)
    return files


def validate_batch(batch_dir: Path, files: list[Path]) -> list[str]:
    errors: list[str] = []
    names = {path.name for path in files}
    if not REQUIRED_NAMES.issubset(names):
        errors.append("missing README.md")
    if not any(path.suffix.lower() == ".xlsx" for path in files):
        errors.append("missing XLSX workbook")
    if not any(path.suffix.lower() == ".pdf" for path in files):
        errors.append("missing PDF review pack")
    if not any(path.suffix.lower() in SUPPORTED_VISUALS for path in files):
        errors.append("missing visual asset; include a visual or an explicitly documented photo placeholder")
    if not batch_dir.name:
        errors.append("batch folder has no name")
    return errors


def package(batch_dir: Path, output: Path) -> tuple[int, int]:
    files = files_for_batch(batch_dir)
    errors = validate_batch(batch_dir, files)
    if errors:
        raise ValueError("; ".join(errors))

    output.parent.mkdir(parents=True, exist_ok=True)
    root_name = batch_dir.name
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            relative = path.relative_to(batch_dir)
            archive_name = str(Path(root_name) / relative)
            archive.write(path, archive_name)

    with zipfile.ZipFile(output) as archive:
        names = archive.namelist()
        if any(name.startswith("__MACOSX/") or "/." in name for name in names):
            raise ValueError("archive contains hidden or macOS metadata files")
    return len(files), len(names)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch_dir", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    batch_dir = args.batch_dir.expanduser().resolve()
    if not batch_dir.is_dir():
        print(f"batch directory does not exist: {batch_dir}", file=sys.stderr)
        return 2
    output = args.output.expanduser().resolve() if args.output else batch_dir.parent / f"{batch_dir.name}.zip"
    try:
        file_count, archive_count = package(batch_dir, output)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        print(f"packaging failed: {exc}", file=sys.stderr)
        return 1
    print(f"packaged {file_count} files into {output} ({archive_count} archive entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
