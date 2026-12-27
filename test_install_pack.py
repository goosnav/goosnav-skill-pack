"""Exercise fresh installs and archive upgrades in disposable repositories."""
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parent
OLD = "goosnav-software-productization"
CURRENT = OLD + "-2-0"


class InstallTests(unittest.TestCase):
    def exercise(self, command):
        with TemporaryDirectory() as temp:
            repo = Path(temp) / "target project"
            repo.mkdir()
            active = repo / ".agents/skills"
            legacy = active / OLD
            backup = repo / ".agents/archive" / OLD

            def install():
                result = subprocess.run([*command, str(repo)], cwd=ROOT, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertTrue((active / "goosnav-master/SKILL.md").is_file())
                for name in ("SKILL.md", "scripts/local_release.py", "assets/browser/run.sh",
                             "assets/browser/run.ps1", "assets/browser/run.command", "assets/browser/run.cmd"):
                    self.assertEqual((active / CURRENT / name).read_bytes(), (ROOT / CURRENT / name).read_bytes())

            install()
            self.assertFalse(legacy.exists())
            self.assertFalse(backup.exists())
            original = ROOT / "archive" / OLD
            shutil.copytree(original, legacy)
            note = legacy / "changes.txt"
            note.write_text("keep my edits")
            install()
            self.assertEqual(note.read_text(), "keep my edits")
            self.assertFalse(backup.exists())
            note.unlink()
            install()
            self.assertFalse(legacy.exists())
            self.assertEqual((backup / "SKILL.md").read_bytes(), (original / "SKILL.md").read_bytes())
            (backup / "notes").touch()
            shutil.copytree(original, legacy)
            install()
            self.assertTrue((backup / "notes").is_file())
            self.assertTrue((legacy / "SKILL.md").is_file())

    @unittest.skipUnless(shutil.which("bash"), "no Bash")
    def test_bash(self):
        self.exercise(["bash", "install-all.sh", "--repo"])

    @unittest.skipUnless(shutil.which("pwsh"), "no PowerShell")
    def test_powershell(self):
        self.exercise(["pwsh", "-NoProfile", "-NonInteractive", "-File", "install-all.ps1",
                       "-Scope", "Repo", "-RepoPath"])


if __name__ == "__main__":
    unittest.main()
