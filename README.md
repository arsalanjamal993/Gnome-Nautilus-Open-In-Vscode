# OpenInVSCode

Simple Python script to quickly open folders in Visual Studio Code directly from the Nautilus (GNOME Files) right-click context menu. It supports both native binaries (`code`/`codium`) and the official Flatpak package installation.

## Dependencies

This extension requires `nautilus-python` (or `python-nautilus` depending on your package manager).

### Ubuntu / Debian

```bash
sudo apt install python3-nautilus

```

### Fedora

```bash
sudo dnf install nautilus-python

```

### Arch Linux

```bash
sudo pacman -S python-nautilus

```

## Installation

1. Clone this repository:

```bash
git clone https://github.com/arsalanjamal993/nautilus-open-in-vscode.git
cd nautilus-open-in-vscode

```

2. Run the installation script:

```bash
sudo ./install.sh

```

3. Restart Nautilus to apply the changes:

```bash
nautilus -q

```

## Features

* **Smart Context Awareness:** Right-click on any folder icon or the empty background workspace inside a directory to open it in VS Code.
* **Fallback Executable Search:** Automatically detects native `code` binaries, `codium`, and falls back to the official Flatpak environment string (`com.visualstudio.code`) dynamically.
