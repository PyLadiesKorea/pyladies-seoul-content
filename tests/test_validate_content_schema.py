import io
import tempfile
import unittest
from pathlib import Path

from scripts.validate_content_schema import run_validation, scan_event_bundles


class EventContentSchemaValidationTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)

    def tearDown(self):
        self.temporary_directory.cleanup()

    def make_bundle(self, name, *, korean_file=True):
        bundle = self.root / "events" / name
        bundle.mkdir(parents=True)
        if korean_file:
            (bundle / "ko.md").write_text("행사 본문\n", encoding="utf-8")
        return bundle

    def test_accepts_valid_event_bundle(self):
        self.make_bundle("20260806-python-workshop")

        self.assertEqual(scan_event_bundles(self.root), [])

    def test_rejects_each_invalid_direct_event_folder_name(self):
        invalid_names = (
            "2026-08-06-python-workshop",
            "20260806-Python-workshop",
            "20260806-python_workshop",
            "20260806-python-workshop-",
            "python-workshop",
        )
        for name in invalid_names:
            self.make_bundle(name)

        violations = scan_event_bundles(self.root)

        self.assertEqual(len(violations), len(invalid_names))
        self.assertEqual(
            {item.path.as_posix() for item in violations},
            {f"events/{name}" for name in invalid_names},
        )
        self.assertEqual(
            {item.reason for item in violations},
            {"invalid-event-slug"},
        )

    def test_requires_korean_markdown_in_each_event_bundle(self):
        self.make_bundle("20260806-python-workshop", korean_file=False)

        violations = scan_event_bundles(self.root)

        self.assertEqual(len(violations), 1)
        self.assertEqual(violations[0].rule_id, "CONTENT-SCHEMA-001")
        self.assertEqual(
            violations[0].path,
            Path("events/20260806-python-workshop/ko.md"),
        )
        self.assertEqual(violations[0].reason, "missing-ko-md")

    def test_only_checks_direct_event_directories(self):
        bundle = self.make_bundle("20260806-python-workshop")
        (bundle / "Nested_Invalid_Name").mkdir()
        events = self.root / "events"
        (events / "Not_A_Directory.md").write_text("본문\n", encoding="utf-8")

        self.assertEqual(scan_event_bundles(self.root), [])

    def test_reports_rule_and_path_and_returns_failure(self):
        self.make_bundle("invalid-folder", korean_file=False)
        output = io.StringIO()

        exit_code = run_validation(self.root, stream=output)
        rendered = output.getvalue()

        self.assertEqual(exit_code, 1)
        self.assertEqual(rendered.count("CONTENT-SCHEMA-001"), 2)
        self.assertIn("events/invalid-folder", rendered)
        self.assertIn("events/invalid-folder/ko.md", rendered)


class GallerySchemaValidationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.gallery = self.root / "gallery"
        self.bundle = self.gallery / "20260815-pycon-kr"
        self.bundle.mkdir(parents=True)
        (self.bundle / "ko.md").write_text(
            "---\ntitle: 부스\npublished: true\n---\n", encoding="utf-8"
        )
        (self.bundle / "pixel.webp").touch()

    def assert_rejected(self, *paths):
        output = io.StringIO()
        self.assertEqual(run_validation(self.root, stream=output), 1)
        for path in paths:
            self.assertIn(
                f"CONTENT-SCHEMA-002 {path.relative_to(self.root)} ", output.getvalue()
            )

    def test_allows_approved_art_with_or_without_translation(self):
        self.assertEqual(run_validation(self.root, stream=io.StringIO()), 0)
        (self.bundle / "en.md").write_text(
            "---\ntitle: Booth\n---\n", encoding="utf-8"
        )
        self.assertEqual(run_validation(self.root, stream=io.StringIO()), 0)

    def test_requires_korean_metadata_and_pixel_art(self):
        files = self.bundle / "ko.md", self.bundle / "pixel.webp"
        for file in files:
            file.unlink()
        self.assert_rejected(*files)

    def test_rejects_extra_files_and_directories(self):
        original = self.bundle / "photo.jpg"
        draft = self.gallery / "draft.webp"
        nested = self.bundle / "drafts"
        original.touch()
        draft.touch()
        nested.mkdir()
        self.assert_rejected(original, draft, nested)

    def test_rejects_bad_slug_and_symlinks(self):
        bad_slug = self.gallery / "invalid"
        linked_bundle = self.gallery / "20260816-linked"
        linked_file = self.bundle / "en.md"
        bad_slug.mkdir()
        linked_bundle.symlink_to(self.bundle)
        linked_file.symlink_to(self.bundle / "ko.md")
        self.assert_rejected(bad_slug, linked_bundle, linked_file)

    def test_rejects_invalid_calendar_date(self):
        invalid = self.gallery / "20260230-day"
        self.bundle.rename(invalid)
        self.assert_rejected(invalid)

    def test_rejects_symlinked_gallery_root(self):
        self.gallery.rename(self.root / "private")
        self.gallery.symlink_to(self.root / "private")
        self.assert_rejected(self.gallery)


class CurrentRepositorySchemaTests(unittest.TestCase):
    def test_all_current_event_bundles_match_the_schema(self):
        repository_root = Path(__file__).resolve().parent.parent

        self.assertEqual(scan_event_bundles(repository_root), [])

    def test_validation_workflow_runs_the_schema_scan(self):
        repository_root = Path(__file__).resolve().parent.parent
        workflow = (
            repository_root / ".github" / "workflows" / "validate-content.yml"
        ).read_text(encoding="utf-8")

        self.assertIn("python -m unittest discover -s tests -v", workflow)
        self.assertIn("python scripts/validate_content_schema.py .", workflow)


if __name__ == "__main__":
    unittest.main()
