# 🚀 OpenInVSCode

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Platform: GNOME](https://img.shields.io/badge/Platform-GNOME%20Nautilus-orange.svg)]()
[![Language: Python](https://img.shields.io/badge/Language-Python-yellow.svg)]()

Tired of opening your terminal just to type `code .` every single time you navigate to a project directory? **OpenInVSCode** fixes this by seamlessly bringing the clean, Windows-style **"Open in VS Code"** right-click context menu straight into your Linux file manager.

---

## 🔥 Features

* **🧠 Smart Context Awareness** – Right-click directly on any folder icon *or* anywhere on the empty background workspace inside a directory to launch your editor instantly.
* **🔍 Dynamic Executable Search** – Automatically detects native `code` binaries, `codium`, or dynamically falls back to the official Flatpak environment (`com.visualstudio.code`) without manual configuration.
* **⚡ Zero Overhead** – Built entirely in pure Python using native `nautilus-python` bindings. Minimalistic, fast, and completely lightweight.

---

## 📦 System Dependencies

Before running the installer, install the `nautilus-python` extension framework for your specific package manager:

| Distribution | Package Manager Command |
| :--- | :--- |
| 🌍 **Ubuntu / Debian** | `sudo apt install python3-nautilus` |
| 🎩 **Fedora** | `sudo dnf install nautilus-python` |
| 🦅 **Arch Linux** | `sudo pacman -S python-nautilus` |

---

## 🛠️ Instant Installation

Get it running on your system in less than 10 seconds. Copy and paste this command block into your terminal:

```bash
# 1. Clone the repository cleanly
git clone https://github.com/arsalanjamal993/Gnome-Nautilus-Open-In-Vscode.git

# 2. Change directory into the repository folder
cd Gnome-Nautilus-Open-In-Vscode

# 3. Make the installation script executable and run it
chmod +x install.sh
sudo ./install.sh

# 4. Restart your Nautilus file manager to apply changes
nautilus -q
