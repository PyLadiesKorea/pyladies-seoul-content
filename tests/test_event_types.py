import re
import unittest
from pathlib import Path

EVENTS = Path(__file__).resolve().parents[1] / "events"
TYPES = {"workshop", "tutorial", "seminar", "conference", "networking", "study", "bookclub", "other"}


def event_types(path):
    """Read just the top-level type codes from a Markdown bundle."""
    _, metadata, _ = re.split(r"(?m)^---[ \t]*$", path.read_text(encoding="utf-8"), maxsplit=2)
    primary = re.search(r"(?m)^type:[ \t]*(.*)$", metadata)
    if not primary:
        raise ValueError(f"{path}: missing primary event type")
    values = [primary[1].strip(" '\"")]
    extra = re.search(r"(?m)^additional_types:[ \t]*(.*)$", metadata)
    if extra:
        if extra[1]:
            codes = extra[1].strip()
            if not (codes.startswith("[") and codes.endswith("]")):
                raise ValueError(f"{path}: additional_types must be a list")
            values.extend(item.strip(" '\"") for item in codes[1:-1].split(",") if item.strip())
        else:
            for line in metadata[extra.end():].strip().splitlines():
                if not line.lstrip().startswith("- "):
                    break
                values.append(line.lstrip()[2:].strip(" '\""))
    return values


class EventTypeTests(unittest.TestCase):
    def test_event_types_are_known_and_unique(self):
        for path in EVENTS.glob("*/ko.md"):
            with self.subTest(slug=path.parent.name):
                types = event_types(path)
                self.assertTrue(types)
                self.assertFalse(set(types) - TYPES)
                self.assertEqual(len(types), len(set(types)))

    def test_hands_on_tutorials_are_findable_under_both_formats(self):
        for slug in (
            "20240629-python-excel-tutorial",
            "20260321-git-tutorial-workshop",
            "20260726-git-tutorial-workshop-2",
        ):
            with self.subTest(slug=slug):
                self.assertEqual(set(event_types(EVENTS / slug / "ko.md")), {"tutorial", "workshop"})

    def test_formats_follow_the_program(self):
        for slug, primary in (
            ("20251016-duckdb-youtube-data", "workshop"),
            ("20251220-year-end-party", "networking"),
            ("20260905-sooyoung-moon-seminar", "seminar"),
            ("20261129-pyladies-asia-conference", "conference"),
        ):
            with self.subTest(slug=slug):
                self.assertEqual(event_types(EVENTS / slug / "ko.md")[0], primary)
