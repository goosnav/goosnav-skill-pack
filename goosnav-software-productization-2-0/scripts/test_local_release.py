"""Builder-side tests. Use real target systems for GUI, policy and first-run evidence."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

import local_release as release


class LocalReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.project = root / "art"
        self.web = self.project / "dist"
        self.web.mkdir(parents=True)
        self.page = self.web / "index.html"
        self.page.write_bytes(b"<!doctype html><title>Pen</title><textarea></textarea>")
        self.license = self.project / "LICENSE"
        self.license.write_text("Fixture license")
        self.notices = self.project / "NOTICE"
        self.notices.write_text("Fixture notices")
        self.out = root / "Pen.zip"
        self.unpacked = root / "Friend's Desk & Études"
        self.unpacked.mkdir()

    def build(self, guide=None):
        release.package(self.project, self.web, self.out, self.license, self.notices, guide)

    def extract(self, guide=None):
        self.build(guide)
        with ZipFile(self.out) as archive:
            for info in archive.infolist():
                path = Path(archive.extract(info, self.unpacked))
                path.chmod(info.external_attr >> 16)

    def check(self):
        return release.check(self.project, self.unpacked, self.web, None)

    def test_flat_zip_exact_payload_and_checksums(self):
        (self.project / ".env").write_text("PRIVATE")
        self.extract()
        self.assertEqual(self.check(), [])
        self.assertEqual({f.name for f in self.unpacked.iterdir()},
                         {"Open.html", "run.sh", "run.command", "run.ps1", "run.cmd",
                          "LICENSE.txt", "THIRD-PARTY-NOTICES.txt", "checksums.sha256", "START HERE.txt"})
        for line in (self.unpacked / "checksums.sha256").read_text().splitlines():
            digest, name = line.split("  ")
            self.assertEqual(digest, hashlib.sha256((self.unpacked / name).read_bytes()).hexdigest())
        with self.assertRaises(ValueError):
            self.build()  # never overwrite a delivered archive
        self.out = self.out.with_name("Second.zip")
        self.build()
        self.assertEqual(self.out.read_bytes(), self.out.with_name("Pen.zip").read_bytes())

    def test_guide_is_shipped_and_changes_to_notices_fail(self):
        guide = self.project / "usage.txt"
        guide.write_text("Save a caption with Save caption.", encoding="utf-8")
        self.extract(guide)
        self.assertIn(b"Save a caption", (self.unpacked / "START HERE.txt").read_bytes())
        self.assertEqual(self.check(), [])
        (self.unpacked / "THIRD-PARTY-NOTICES.txt").write_bytes(b"changed")
        self.assertTrue(any("Checksums" in issue for issue in self.check()))
        (self.unpacked / "LICENSE.txt").unlink()
        (self.unpacked / ".env").touch()
        self.assertTrue(any("LICENSE" in issue for issue in self.check()))
        self.assertTrue(any(".env" in issue for issue in self.check()))


    def test_existing_contributor_script_is_preserved(self):
        old = self.project / "run.command"
        old.write_text("#!/bin/sh\nuv sync --locked\n")
        old.chmod(0o755)
        with self.assertRaisesRegex(ValueError, "Differs"):
            self.build()
        self.assertIn("uv sync", old.read_text())
        self.assertFalse((self.project / "run.sh").exists())
        self.assertFalse(self.out.exists())

    def test_command_only_and_nested_launchers_fail_in_either_root(self):
        self.extract()
        for root in (self.project, self.unpacked):
            nested = root / "scripts"
            nested.mkdir()
            for name in ("run.sh", "run.ps1", "run.cmd"):
                (root / name).rename(nested / name)
                self.assertTrue(any(str(root / name) in issue for issue in self.check()))
        self.assertGreaterEqual(len(self.check()), 6)

    def test_wrong_payload_or_script_fails(self):
        self.extract()
        (self.project / "Open.html").write_text("stale")
        (self.unpacked / "run.cmd").write_text("powershell -ExecutionPolicy Bypass")
        (self.unpacked / "Open.html").unlink()
        self.assertTrue(any("Stale" in issue for issue in self.check()))
        with self.assertRaises(ValueError):
            release.check(self.project, self.project, self.web, None)

    def test_incomplete_bundle_fails(self):
        self.page.write_text('<html><script type="module" src="./app.js"></script></html>')
        with self.assertRaisesRegex(ValueError, "Inline"):
            self.build()
        (self.web / "app.js").touch()
        with self.assertRaisesRegex(ValueError, "dependencies"):
            self.build()

    @unittest.skipUnless(os.name == "posix", "POSIX shell modes and symlinks")
    def test_modes_and_links(self):
        self.extract()
        (self.unpacked / "run.command").chmod(0o644)
        sh = self.unpacked / "run.sh"
        sh.unlink()
        sh.symlink_to(self.project / "run.sh")
        self.assertTrue(any("executable bit" in issue for issue in self.check()))
        self.assertTrue(any("run.sh" in issue for issue in self.check()))

    @unittest.skipUnless(os.name == "posix", "POSIX dispatch test")
    def test_shell_dispatch_without_command_or_developer_tools(self):
        self.extract()
        tools = self.project / "test-bin"
        tools.mkdir()
        # Capture the OS handoff on this host, without pretending to test Finder.
        for name in ("open", "xdg-open"):
            script = tools / name
            script.write_text('#!/bin/sh\n[ "$#" = 1 ] || exit 1\nprintf "%s" "$1"\n')
            script.chmod(0o755)
        for system in ("Darwin", "Linux"):
            (tools / "uname").write_text(f"#!/bin/sh\necho {system}\n")
            (tools / "uname").chmod(0o755)
            for root in (self.project, self.unpacked):
                for name in ("run.sh", "run.command"):
                    result = subprocess.run([str(root / name)], cwd=tools, env={"PATH": str(tools)},
                                            capture_output=True, text=True, check=True)
                    self.assertEqual(Path(result.stdout).resolve(), (root / "Open.html").resolve())
        (self.unpacked / "run.command").unlink()
        command = ["/bin/sh", str(self.unpacked / "run.sh")]
        subprocess.run(command, env={"PATH": str(tools)}, check=True, capture_output=True)
        (self.unpacked / "Open.html").unlink()
        result = subprocess.run(command, env={"PATH": str(tools)}, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"Open.html", result.stderr)

    def test_native_cmd_does_not_rely_on_script_policy(self):
        cmd = self.project / "run.cmd"
        cmd.write_text('powershell.exe -File "%~dp0run.ps1"')
        with self.assertRaisesRegex(ValueError, "without PowerShell"):
            release.check_script(cmd, None)


    def test_native_layout_rejects_script_disguises_and_setup(self):
        self.extract()
        for name, body in (("run.sh", "exec ./run.command"), ("run.command", "uv sync --locked"),
                           ("run.ps1", "Set-ExecutionPolicy Bypass"), ("run.cmd", "npm install")):
            path = self.unpacked / name
            path.write_bytes(("#!/bin/sh\n" + body).encode())
        shutil.copyfile(self.unpacked / "run.cmd", self.unpacked / "Pen.exe")
        result = subprocess.run([sys.executable, release.__file__, "check", "--project", self.project,
                                 "--package", self.unpacked, "--native", "Pen.app", "Pen.exe", "Pen"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stderr)
        for name in (*release.SCRIPTS, "Pen.app", "Pen.exe", str(self.unpacked / "Pen")):
            self.assertIn(name, result.stderr)


if __name__ == "__main__":
    unittest.main()
