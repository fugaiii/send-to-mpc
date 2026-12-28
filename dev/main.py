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
        print("CODE: 5; Zenity absent on system. Hint: install Zenity the file picker (see README)")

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
        return None

#<---------------------MAIN CODE------------------------>

root = tk.Tk()
root.withdraw()

while True:
    test = pick_file()
    if test is None:
        print("CODE: 1; Didn't select a file. Hint: select a file in the file picker")
        sys.exit()
    elif not test.is_file():
        print("CODE: 2; Not a file. Hint: select a file")
        sys.exit()
    elif test.suffix.lower() not in (".txt", ".psv"):
        print("CODE: 3; Not a supported file type. Hint: select a file ending in .txt or .psv")
        sys.exit()
    elif test.stat().st_size == 0:
        print("CODE: 4; Empty file. Hint: try selecting another file that is not empty")
        sys.exit()

    elif test.is_file() and test.stat().st_size != 0 and test.suffix.lower() in (".txt", ".psv"):
        print("CODE: 0; Clear.")
        path = test
        break

    else:
        print("Unknown code.")
        sys.exit()


print(path)


#time = datetime.now()
#filename_time = time.strftime("%Y-%m-%d_%H-%M-%S")