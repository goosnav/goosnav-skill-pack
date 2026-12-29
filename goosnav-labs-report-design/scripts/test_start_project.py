"""Offline tests with synthetic archives. No Brain access required."""

from hashlib import sha256
from io import BytesIO
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import start_project as starter


class ProjectTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.dest = self.root / "new project"
        self.brain = self.root / "brain"

    def fixture(self, kind, extra=None):
        files = {"main.tex": b"Draft", "README.txt": b"Test", "chimera.pdf": b"Logo",
                 f"labs-{kind}.sty": b"Style"}
        files.update(extra or {})
        buffer = BytesIO()
        with ZipFile(buffer, "w") as archive:
            for name, data in files.items():
                archive.writestr(name, data)
        path = self.brain / starter.TEMPLATES / f"Goosnav-Labs-{kind.title()}.zip"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(buffer.getvalue())
        pin = patch.dict(starter.DIGESTS, {kind: sha256(path.read_bytes()).hexdigest()})
        pin.start()
        self.addCleanup(pin.stop)
        return path, files

    def invoke(self, kind, *args):
        with patch("sys.argv", ["start_project", kind, str(self.dest), *map(str, args)]):
            starter.main()

    def test_both_inputs_copy_all_files_and_preserve_existing_work(self):
        for kind, option in (("report", "--archive"), ("slides", "--brain")):
            path, files = self.fixture(kind)
            self.dest = self.root / kind
            self.invoke(kind, option, path if option == "--archive" else self.brain)
            self.assertEqual({p.name: p.read_bytes() for p in self.dest.iterdir()}, files)
            (self.dest / "main.tex").write_text("User changes")
            with self.assertRaises(FileExistsError):
                starter.create_project(kind, path.read_bytes(), self.dest)
            self.assertEqual((self.dest / "main.tex").read_text(), "User changes")

    @unittest.skipUnless(shutil.which("git"), "Git unavailable")
    def test_pinned_tree_works_without_modifying_the_checkout(self):
        path, _ = self.fixture("report")
        git = ["git", "-C", str(self.brain)]
        subprocess.run([*git, "init", "-q"], check=True)
        subprocess.run([*git, "add", "-f", str(path.relative_to(self.brain))], check=True)
        tree = subprocess.check_output([*git, "write-tree"], text=True).strip()
        path.write_bytes(b"Local changes")
        with patch.object(starter, "REVISION", tree):
            self.invoke("report", "--brain", self.brain)
        self.assertEqual((self.dest / "main.tex").read_bytes(), b"Draft")
        self.assertEqual(path.read_bytes(), b"Local changes")

    def test_changed_or_wrong_archive_leaves_no_project(self):
        path, _ = self.fixture("slides")
        for kind, data in (("report", path.read_bytes()), ("slides", path.read_bytes() + b"!")):
            with self.assertRaises(ValueError):
                starter.create_project(kind, data, self.dest)
            self.assertFalse(self.dest.exists())

    def test_reject_nested_paths_even_if_pinned(self):
        path, _ = self.fixture("slides", {"../escape.tex": b"Outside"})
        with self.assertRaises(ValueError):
            starter.create_project("slides", path.read_bytes(), self.dest)
        self.assertFalse(self.dest.exists())
        self.assertFalse((self.root / "escape.tex").exists())


if __name__ == "__main__":
    unittest.main()
