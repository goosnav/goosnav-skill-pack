"""Exercise fresh installs and archive upgrades in disposable repositories."""
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parent
PRODUCTIZATION = "goosnav-software-productization-2-0"
WEB_DESIGN = "goosnav-labs-webdesign"
GAMES = "goosnav-games-and-animation"
RETIRED = ("goosnav-software-productization", "goosnav-fieldwork")


class InstallTests(unittest.TestCase):
    def exercise(self, command):
        with TemporaryDirectory() as temp:
            repo = Path(temp) / "target project"
            repo.mkdir()
            active = repo / ".agents/skills"
            archive = repo / ".agents/archive"

            def install():
                result = subprocess.run([*command, str(repo)], cwd=ROOT, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                for name in ("goosnav-master", PRODUCTIZATION, WEB_DESIGN, "goosnav-labs-report-design", GAMES):
                    self.assertEqual((active / name / "SKILL.md").read_bytes(), (ROOT / name / "SKILL.md").read_bytes())
                for name in ("scripts/local_release.py", "assets/browser/run.sh",
                             "assets/browser/run.ps1", "assets/browser/run.command", "assets/browser/run.cmd"):
                    self.assertEqual((active / PRODUCTIZATION / name).read_bytes(), (ROOT / PRODUCTIZATION / name).read_bytes())

            install()
            for name in RETIRED:
                self.assertFalse((active / name).exists())
                self.assertFalse((archive / name).exists())
                shutil.copytree(ROOT / "archive" / name, active / name)
                (active / name / "changes.txt").write_text("keep my edits")
            install()
            for name in RETIRED:
                note = active / name / "changes.txt"
                self.assertEqual(note.read_text(), "keep my edits")
                self.assertFalse((archive / name).exists())
                note.unlink()

            # An otherwise identical directory linked from elsewhere stays put.
            old = active / "goosnav-fieldwork"
            external = repo / "custom location"
            old.rename(external)
            try:
                old.symlink_to(external, target_is_directory=True)
            except OSError:  # Symlinks may be unavailable on Windows.
                external.rename(old)
            else:
                install()
                self.assertTrue(old.is_symlink())
                self.assertFalse((archive / old.name).exists())
                old.unlink()
                external.rename(old)

            install()
            for name in RETIRED:
                self.assertFalse((active / name).exists())
                original = ROOT / "archive" / name
                self.assertEqual((archive / name / "SKILL.md").read_bytes(), (original / "SKILL.md").read_bytes())
                (archive / name / "notes").touch()
                shutil.copytree(original, active / name)
            install()
            for name in RETIRED:
                self.assertTrue((archive / name / "notes").is_file())
                self.assertTrue((active / name / "SKILL.md").is_file())

    def check_game_files(self, command):
        """Keep extra projects out and reject linked references before replacing a good install."""
        with TemporaryDirectory() as temp:
            source = shutil.copytree(ROOT / GAMES, Path(temp) / GAMES)
            repo = Path(temp) / "game project"
            repo.mkdir()
            target = repo / ".agents/skills" / GAMES

            def files(folder):
                return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*")
                        if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts}

            expected = files(source)
            (source / "references" / "demo").mkdir()
            (source / "references" / "demo" / "package.json").write_text("{}")
            (source / "scripts" / "plugin.js").write_text("// inert fixture")
            install = [*command, str(repo)]
            subprocess.run(install, cwd=source, capture_output=True, check=True)
            self.assertEqual(files(target), expected)

            guide = source / "references" / "project-guide.md"
            guide.unlink()
            try:
                guide.symlink_to(source / "SKILL.md")
            except OSError:  # Missing input still has to leave the last good install intact.
                pass
            result = subprocess.run(install, cwd=source, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(files(target), expected)

    @unittest.skipUnless(shutil.which("bash"), "no Bash")
    def test_bash(self):
        self.exercise(["bash", "install-all.sh", "--repo"])
        self.check_game_files(["bash", "install.sh", "--repo"])

    @unittest.skipUnless(shutil.which("pwsh"), "no PowerShell")
    def test_powershell(self):
        self.exercise(["pwsh", "-NoProfile", "-NonInteractive", "-File", "install-all.ps1",
                       "-Scope", "Repo", "-RepoPath"])
        self.check_game_files(["pwsh", "-NoProfile", "-NonInteractive", "-File", "install.ps1",
                               "-Scope", "Repo", "-RepoPath"])


if __name__ == "__main__":
    unittest.main()
