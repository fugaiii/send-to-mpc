# Runs the real dev/main.py with a pretend file picker and pretend typing,
# because nobody is there to click on things in GitHub Actions.
# Run it yourself with: python3 tests/test_main.py

import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN = ROOT / "dev" / "main.py"

# Starts main.py, but "picks" the file we give it (or opens the real picker for REAL).
# Zenity is hidden so that Linux uses the tkinter picker too.
LAUNCHER = """
import runpy, shutil, sys
from tkinter import filedialog
main, picked = sys.argv[1:3]
shutil.which = lambda *args, **kwargs: None
if picked != "REAL":
    filedialog.askopenfilename = lambda **kwargs: picked
runpy.run_path(main, run_name="__main__")
"""
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8"}
STAMP = r"_\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}\.psv"


class RenamerTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def run_main(self, filename, *answers, content="obs data"):
        """Run main.py on a new file. Gives back what it printed and the file's name after."""
        picked = ""
        if filename:
            file = self.folder / filename
            file.write_text(content, encoding="utf-8")
            picked = str(file)
        result = subprocess.run(
            [sys.executable, "-c", LAUNCHER, str(MAIN), picked],
            input="".join(answer + "\n" for answer in answers),
            capture_output=True, encoding="utf-8", env=ENV, timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        names = [file.name for file in self.folder.iterdir()]
        if filename:
            self.assertEqual(len(names), 1, names)
            self.assertEqual((self.folder / names[0]).read_text(encoding="utf-8"), content)
        return result.stdout, names[0] if names else None

    def test_rename_with_asteroids(self):
        _, name = self.run_main("obs.txt", "y", "2024 YR4", "y", "y")
        self.assertRegex(name, "^MPC_2024-YR4_asteroids" + STAMP + "$")

    def test_rename_without_asteroids(self):
        _, name = self.run_main("obs.PSV", "y", "C/2023 A3 (Tsuchinshan-ATLAS)", "n", "y")
        self.assertRegex(name, "^MPC_C-2023-A3-Tsuchinshan-ATLAS" + STAMP + "$")

    def test_spaces_and_accents_in_filename(self):
        _, name = self.run_main("my obs é.txt", "y", "Ceres", "n", "y")
        self.assertRegex(name, "^MPC_Ceres" + STAMP + "$")

    def test_typos_ask_again(self):
        out, name = self.run_main("obs.txt", "x", "y", "Ceres", "x", "n", "x", "y")
        self.assertEqual(out.count("CODE: 6"), 3)
        self.assertRegex(name, "^MPC_Ceres" + STAMP + "$")

    def test_bad_object_names_ask_again(self):
        out, name = self.run_main("obs.txt", "y", "", "  ", "--", "Cerès!", "Ceres", "n", "y")
        self.assertEqual(out.count("CODE: 6"), 3)
        self.assertEqual(out.count("CODE: 7"), 1)
        self.assertRegex(name, "^MPC_Ceres" + STAMP + "$")

    def test_saying_no_keeps_the_old_name(self):
        _, name = self.run_main("obs.txt", "y", "Ceres", "n", "n")
        self.assertEqual(name, "obs.txt")

    def test_cancel(self):
        out, _ = self.run_main(None)
        self.assertIn("CODE: 1", out)

    def test_wrong_file_type(self):
        out, name = self.run_main("photo.jpg")
        self.assertIn("CODE: 3", out)
        self.assertEqual(name, "photo.jpg")

    def test_empty_file(self):
        out, name = self.run_main("obs.txt", content="")
        self.assertIn("CODE: 4", out)
        self.assertEqual(name, "obs.txt")

    def test_real_picker_opens(self):
        """Open the real picker: it should wait for someone to click, not crash or close."""
        process = subprocess.Popen(
            [sys.executable, "-c", LAUNCHER, str(MAIN), "REAL"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            encoding="utf-8", env=ENV,
        )
        try:
            time.sleep(8)
            still_open = process.poll() is None
            if still_open and os.environ.get("SCREENSHOT"):
                self.take_screenshot(os.environ["SCREENSHOT"])
        finally:
            process.kill()
            out, _ = process.communicate()
        self.assertTrue(still_open, "The picker closed by itself:\n" + out)

    def take_screenshot(self, filename):
        # just a nice extra, so a failed screenshot doesn't fail the test
        try:
            from PIL import ImageGrab
            ImageGrab.grab().save(filename)
        except Exception as error:
            print("Couldn't take a screenshot:", error)


if __name__ == "__main__":
    unittest.main(verbosity=2)
