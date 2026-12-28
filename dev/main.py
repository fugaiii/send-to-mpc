import tkinter as tk
from tkinter import filedialog

from pathlib import Path
from datetime import datetime

import sys
import shutil
import subprocess

#<------------------------------>

def pick_file():
    if sys.platform == "linux":
        if shutil.which("zenity"):
            result = subprocess.run(["zenity", "--file-selection"], capture_output=True, text=True)
            picked = result.stdout.strip()
            if picked:
                return Path(picked).resolve()
            return None
        print("Tip: install zenity for a nicer file picker (Debian/Ubuntu: sudo apt install zenity)")

    else:
        selected_file = filedialog.askopenfilename(
            title="Select file",
            filetypes=[("Text and PSV files", "*.txt *.psv"),
                        ("Text files", "*.txt"),
                        ("PSV files", "*.psv"),
                        ("All files", "*.*")]
        )

        if selected_file:
            absolute_path = Path(selected_file).resolve()
            return absolute_path
        else:
            print("No file selected")
            return None

#<------------------------------------------------------>
#----------------------MAIN CODE

root = tk.Tk()
root.withdraw()

while True:
    test = pick_file()
    if test is None:
        print("Didn't select a file/Doesn't exist.")
        sys.exit()
    elif test.is_file() and test.stat().st_size != 0 and test.suffix.lower() in (".txt", ".psv"):
        path = test
        break
    else:
        print("""Not a file/File is empty.
Please try again.""")
        break

print(path)


time = datetime.now()

filename_time = time.strftime("%Y-%m-%d_%H-%M-%S")