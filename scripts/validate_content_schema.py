#!/usr/bin/env python3
"""Validate the filesystem schema for public event and gallery bundles."""

import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Iterable, TextIO

EVENTS_DIRECTORY = "events"
BUNDLE_PATTERN = re.compile(
    r"^[0-9]{8}-[a-z0-9]+(?:-[a-z0-9]+)*$"
)
RULE_ID = "CONTENT-SCHEMA-001"
GALLERY_RULE_ID = "CONTENT-SCHEMA-002"


@dataclass(frozen=True)
class SchemaViolation:
    rule_id: str
    path: Path
    reason: str


def event_bundle_directories(root: Path) -> Iterable[Path]:
    events_directory = root / EVENTS_DIRECTORY
    if not events_directory.is_dir():
        return
    for path in sorted(events_directory.iterdir(), key=lambda item: item.name):
        if path.is_dir():
            yield path


def scan_event_bundles(root: Path) -> list[SchemaViolation]:
    root = root.resolve()
    violations = []
    for bundle in event_bundle_directories(root):
        relative_bundle = bundle.relative_to(root)
        if BUNDLE_PATTERN.fullmatch(bundle.name) is None:
            violations.append(
                SchemaViolation(RULE_ID, relative_bundle, "invalid-event-slug")
            )

        korean_file = bundle / "ko.md"
        if not korean_file.is_file():
            violations.append(
                SchemaViolation(
                    RULE_ID,
                    korean_file.relative_to(root),
                    "missing-ko-md",
                )
            )
    return violations


def scan_gallery_bundles(root: Path) -> list[SchemaViolation]:
    gallery = root / "gallery"
    if gallery.is_symlink() or (gallery.exists() and not gallery.is_dir()):
        return [SchemaViolation(GALLERY_RULE_ID, Path("gallery"), "invalid-gallery")]
    if not gallery.exists():
        return []

    violations = []
    required = {"ko.md", "pixel.webp"}
    allowed = required | {"en.md"}
    for bundle in sorted(gallery.iterdir()):
        relative = bundle.relative_to(root)
        if (
            bundle.is_symlink()
            or not bundle.is_dir()
            or not BUNDLE_PATTERN.fullmatch(bundle.name)
        ):
            violations.append(
                SchemaViolation(GALLERY_RULE_ID, relative, "invalid-bundle")
            )
            continue
        try:
            date.fromisoformat(bundle.name[:8])
        except ValueError:
            violations.append(
                SchemaViolation(GALLERY_RULE_ID, relative, "invalid-date")
            )
        files = set()
        for path in sorted(bundle.iterdir()):
            if path.is_symlink() or not path.is_file() or path.name not in allowed:
                violations.append(
                    SchemaViolation(
                        GALLERY_RULE_ID, path.relative_to(root), "unexpected-file"
                    )
                )
            else:
                files.add(path.name)
        for name in sorted(required - files):
            violations.append(
                SchemaViolation(GALLERY_RULE_ID, relative / name, "missing-file")
            )
    return violations


def run_validation(root: Path, stream: TextIO = sys.stdout) -> int:
    root = root.resolve()
    bundles = list(event_bundle_directories(root))
    violations = scan_event_bundles(root) + scan_gallery_bundles(root)
    if not violations:
        print(
            f"Content schema validation passed: {len(bundles)} event bundle(s) and gallery checked.",
            file=stream,
        )
        return 0

    print(
        f"Content schema validation failed: {len(violations)} violation(s).",
        file=stream,
    )
    for violation in violations:
        print(
            f"{violation.rule_id} {violation.path} {violation.reason}",
            file=stream,
        )
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "root",
        nargs="?",
        default=Path.cwd(),
        type=Path,
        help="Repository root to scan (default: current directory)",
    )
    args = parser.parse_args()
    return run_validation(args.root)


if __name__ == "__main__":
    raise SystemExit(main())
