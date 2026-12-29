#import stuff ok ok

import tkinter as tk
from tkinter import filedialog
from pathlib import Path

import string
import re

from datetime import datetime
import time

import sys
import shutil
import subprocess

#<------------------------------>

#file picker; check for linux' file picker cuz ahhhh it's complicated and i no no want it ugly
def pick_file():
    if sys.platform == "linux":
        if shutil.which("zenity"):
            result = subprocess.run(["zenity", "--file-selection"], capture_output=True, text=True)
            picked = result.stdout.strip()
            if picked:
                return Path(picked).resolve()
            return None
        print("CODE: 5; Zenity absent on system. Hint: install Zenity the file picker (see README)")

    #which file types to accept
    selected_file = filedialog.askopenfilename(
        title="Select file",
        filetypes=[("Text and PSV files", "*.txt *.psv"),
                    ("Text files", "*.txt"),
                    ("PSV files", "*.psv"),
                    ("All files", "*.*")]
    )

    #give back the path (if it's there)
    if selected_file:
        absolute_path = Path(selected_file).resolve()
        return absolute_path
    else:
        return None

#<---------------------MAIN CODE------------------------>

#a secret window that doesn't actually exist
root = tk.Tk()
root.withdraw()

#torture the user; i had fun coming up with all these error codes btw
#seriously tho, just checks for bad formats, empty files, etc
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

    #main check
    elif test.is_file() and test.stat().st_size != 0 and test.suffix.lower() in (".txt", ".psv"):
        print("CODE: 0; Clear.")
        path = test
        break

    else:
        print("Unknown code. Contact the developer.") #oop
        sys.exit()

print(path)

#check the path !!!!!very important yes
while True:
    verification = input("Is this the correct path? (y/n): ").strip().lower()
    if verification == "y":
        break
    elif verification == "n":
        sys.exit()
    else:
        print("CODE: 6; Invalid input. Hint: try again")
        time.sleep(1)
        continue

#add the object name
allowed_symbols = list(string.ascii_letters) + list(string.digits) + ["-", "_", "/", "(", ")", " "]
while True:
    objects = input("What's the object that's being observed here? (write the name as normal, only ENG) - ")

    if not objects:
        print("CODE: 6; Invalid input. Hint: try again")
        continue

    if all(char in allowed_symbols for char in objects):
        fix = str.maketrans({" ": "-", "/": "-", "(": "-", ")": "-"})
        fixed_object = objects.translate(fix)
        fixed_object = re.sub(r"-+", "-", fixed_object).strip("-_")
        if not fixed_object: #fight against empty object names
            print("CODE: 6; Invalid input. Hint: try again")
            continue
        break
    else:
        print("CODE: 7; Invalid characters. Hint: use only English letters, numbers, spaces, -, _, /, (, )")
        continue

print(fixed_object)

#ask if there are asteroids
while True:
    asteroids = input("Any asteroids here? (y/n): ").strip().lower()
    if asteroids == "y":
        asteroids_bool = True
        break
    elif asteroids == "n":
        asteroids_bool = False
        break
    else:
        print("CODE: 6; Invalid input. Hint: try again")
        time.sleep(1)
        continue

#put everything together
now = datetime.now()
filename_time = now.strftime("_%Y-%m-%d_%H-%M-%S")
if asteroids_bool:
    name = f"_{fixed_object}_asteroids"
    filename_together = f"MPC{name}{filename_time}.psv"
else:
    filename_together = f"MPC_{fixed_object}{filename_time}.psv"
print(filename_together)

#check everything
while True:
    verification_2 = input("Is everything right? (y/n): ").strip().lower()
    if verification_2 == "y":
        break
    elif verification_2 == "n":
        sys.exit()
    else:
        print("CODE: 6; Invalid input. Hint: try again")
        time.sleep(1)
        continue

#rename
renamed_file = path.with_name(filename_together)
try:
    path.replace(renamed_file)
except OSError:
    print("CODE: 8; Couldn't rename the file. Hint: close the file if it's open somewhere, check that you're allowed to change things in that folder, or try a shorter object name")
    sys.exit()

print("CODE: 0; Clear.")
