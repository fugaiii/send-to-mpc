# send-to-mpc
A small Python script that renames files using a basic template

`MPC_[object-name](_asteroids)_YYYY-MM-DD_[hrs-mins-secs].psv`

## Install process:
Choose your operating system:




<details>
<summary>Windows</summary>
<br>

1. Check your current Python version: open Powershell and check it with this:

```powershell
py --version
```
If it says `3.10` or newer, you can skip the second step.

2. Install Python install manager from the [Microsoft Store](https://apps.microsoft.com/detail/9nq7512cxl7t?ocid=webpdpshare) and install Python from there (even if Python is already installed; it might be outdated).
   <br><small>**Note:** Outdated Python can have missing/old `tkinter`, which this program mainly uses.</small>

3. Open Terminal and run these commands:
```powershell
git clone https://github.com/fugaiii/send-to-mpc.git
cd send-to-mpc/dev
```
<details>
<summary>Don't have git installed?</summary>
<br>
Run this command in Powershell:

```powershell
winget install --id Git.Git -e --source winget
```
Wait for it to finish installing and then continue with the steps.

Optional: check if git actually got installed. Close this terminal, open a new one, and run `git --version` to check; it should print the version if it's installed.

</details>
</details>




<details>
<summary>macOS</summary>
<br>

1. Check your current Python version: open Terminal and check it with this:

```bash
python3 --version
```
If it says `3.10` or newer, you can skip the second step.

2. Install Python from the [Python download page](https://www.python.org/downloads/) (even if `python3` is already installed; it might be outdated).
   <br><small>**Note:** Outdated Python can have missing/old `tkinter`, which this program mainly uses.</small>

3. Open Terminal and run these commands:
```bash
git clone https://github.com/fugaiii/send-to-mpc.git
cd send-to-mpc/dev
```
<details>
<summary>Don't have git installed?</summary>
<br>
Run this command in the terminal:

```bash
xcode-select --install
```
Click `Install` and wait for it to finish. Then, continue with the installation.

Optional: check if git actually got installed. Run `git --version` to check; it should print the version if it's installed.

</details>
</details>





<details>
<summary>Linux-based</summary>

> NOTE: 
> Python almost always comes pre-installed on Linux-based OS's. If you do not have it, please consult Google.

1. Check if you have Zenity installed. It's not required, but the file picker looks much nicer with it (without it, you get `CODE: 5` and a plain file picker). Run `zenity --version`, if it prints the version, you can skip ahead to the second step.
If it prints `command not found`, install Zenity using your package manager.

Debian/Ubuntu/Linux Mint/Pop!_OS: `sudo apt update && sudo apt install zenity` <br>
Fedora/RHEL/CentOS/AlmaLinux/Rocky Linux: `sudo dnf install zenity` <br>
Arch/Manjaro: `sudo pacman -S zenity` <br>
openSUSE: `sudo zypper install zenity` <br>
Gentoo: `sudo emerge -a gnome-extra/zenity` <br>
Alpine: `sudo apk add zenity` <br>

Optional: check if zenity actually got installed. Run `zenity --version` to check; it should print the version if it's installed.

2. Open Terminal and run these commands:
```bash
git clone https://github.com/fugaiii/send-to-mpc.git
cd send-to-mpc/dev
```
<details>
<summary>Don't have git installed?</summary>
<br>

Install it using your package manager:

Debian/Ubuntu/Linux Mint/Pop!_OS: `sudo apt update && sudo apt install git` <br>
Fedora/RHEL/CentOS/AlmaLinux/Rocky Linux: `sudo dnf install git` <br>
Arch/Manjaro: `sudo pacman -S git` <br>
openSUSE: `sudo zypper install git` <br>
Gentoo: `sudo emerge -a dev-vcs/git` <br>
Alpine: `sudo apk add git` <br>

Optional: check if git actually got installed. Run `git --version` to check; it should print the version if it's installed.

</details>
</details>

---

## Running it:
It is pretty much the same command inside send-to-mpc/dev
<br>

Windows: `py main.py` <br>
macOS/Linux: `python3 main.py`

---

## Updating:
All systems update the same way using these commands:
<br>

```
cd send-to-mpc
git pull
```

---

<details>
<summary>For testers</summary>
<br>

> NOTE:
> Use a **copy** of a file, because this program actually renames it!

**Picking a file:**

| Try this | Should happen |
| :--- | :--- |
| Pick a normal `.txt` or `.psv` | Prints the full path (absolute path) and `CODE: 0; Clear.` |
| Pick a file with spaces or accents in its name | Prints the full path (absolute path) and `CODE: 0; Clear.` |
| Pick an empty `.txt` | `CODE: 4; Empty file. Hint: try selecting another file that is not empty` |
| Pick another type, like a photo (choose "All files") | `CODE: 3; Not a supported file type. Hint: select a file ending in .txt or .psv` |
| Press Cancel | `CODE: 1; Didn't select a file. Hint: select a file in the file picker` |

**Answering the questions:**

| Try this | Should happen |
| :--- | :--- |
| Type something other than `y` or `n` at any y/n question | `CODE: 6; Invalid input. Hint: try again`, and it asks again |
| Type `n` at "Is this the correct path?" or "Is everything right?" | The program closes and the file keeps its old name |
| Type a normal object name, like `2024 YR4` | It becomes `2024-YR4` |
| Leave the object name empty, or type only spaces or `-` | `CODE: 6; Invalid input. Hint: try again`, and it asks again |
| Type an object name with other symbols or letters, like `Cerès!` | `CODE: 7; Invalid characters.` and a hint, and it asks again |
| Answer everything and type `y` at the end | `CODE: 0; Clear.`, and the file gets its new name in the same folder |

</details>
