"""Behavior checks for catalog drift detection; uses temporary pack fixtures."""
from pathlib import Path
import tempfile
import unittest

from catalog import validate_catalog


def row(name: str, path: str | None = None) -> str:
    return f"| `{name}` | `{path or name + '/SKILL.md'}` | Use | Boundary |\n"


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write_skill("alpha")
        self.write_skill("beta", extra=True)
        self.table = row("alpha") + row("beta", "extra-skills/beta/SKILL.md")

    def write_skill(self, name, extra=False, declared_name=None):
        folder = self.root / "extra-skills" / name if extra else self.root / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(f"---\nname: {declared_name or name}\ndescription: A fixture.\n---\n")

    def test_complete_catalog_in_pack_and_standalone(self):
        self.assertEqual(validate_catalog(self.table, self.root), [])
        self.assertEqual(validate_catalog(self.table), [])

    def test_added_skill_requires_route(self):
        self.write_skill("gamma")
        self.assertTrue(any("missing skill: gamma" in x for x in validate_catalog(self.table, self.root)))

    def test_removed_skill_leaves_stale_route(self):
        (self.root / "alpha/SKILL.md").unlink()
        self.assertTrue(any("stale skill: alpha" in x for x in validate_catalog(self.table, self.root)))

    def test_moved_skill_requires_path_update(self):
        table = row("alpha") + row("beta")
        self.assertTrue(any("wrong path for beta" in x for x in validate_catalog(table, self.root)))

    def test_duplicate_names_and_paths_fail_standalone(self):
        errors = validate_catalog(self.table + row("alpha"))
        self.assertTrue(any("duplicate skill" in x for x in errors))
        self.assertTrue(any("duplicate path" in x for x in errors))

    def test_bad_path_and_malformed_row_fail(self):
        for path in ("../alpha/SKILL.md", "/alpha/SKILL.md", "alpha/references/SKILL.md"):
            with self.subTest(path=path):
                self.assertTrue(validate_catalog(row("alpha", path)))
        self.assertTrue(validate_catalog("| `alpha` | missing | Use |"))
        self.assertTrue(validate_catalog("No catalog"))

    def test_mismatched_source_identity_fails(self):
        self.write_skill("gamma", declared_name="delta")
        self.assertTrue(any("mismatched source name" in x for x in validate_catalog(self.table, self.root)))

    def test_same_name_in_two_locations_fails(self):
        self.write_skill("alpha", extra=True)
        self.assertTrue(any("duplicate source name" in x for x in validate_catalog(self.table, self.root)))


if __name__ == "__main__":
    unittest.main()
