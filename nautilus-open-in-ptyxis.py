#!/usr/bin/python3
import shutil
import subprocess
import logging
import os
from gettext import gettext

from gi import require_version

try:
    require_version("Nautilus", "4.1")
except ValueError:
    require_version("Nautilus", "4.0")

require_version("Gtk", "4.0")
from gi.repository import GObject, Nautilus

FLATPAK_NAME = "com.visualstudio.code"

if os.environ.get("NAUTILUS_VSCODE_DEBUG", "False") == "True":
    logging.basicConfig(level=logging.DEBUG)


class VSCodeNautilus(GObject.GObject, Nautilus.MenuProvider):
    def __init__(self):
        super().__init__()
        self.is_select = False

    def get_file_items(self, files: list[Nautilus.FileInfo]):
        """Return to menu when click on any file/folder"""
        if not self.only_one_file_info(files):
            return []

        menu = []
        fileInfo = files[0]
        self.is_select = False

        if fileInfo.is_directory():
            self.is_select = True
            dir_path = self.get_abs_path(fileInfo)

            logging.debug("Selecting a directory!!")
            logging.debug(f"Create a menu item for entry {dir_path}")
            menu_item = self._create_nautilus_item(dir_path)
            menu.append(menu_item)

        return menu

    def get_background_items(self, directory):
        """Returns the menu items to display when no file/folder is selected
        (i.e. when right-clicking the background)."""
        if self.is_select:
            self.is_select = False
            return []

        menu = []
        if directory.is_directory():
            dir_path = self.get_abs_path(directory)

            logging.debug("Nothing is selected. Launch from backgrounds!!")
            logging.debug(f"Create a menu item for entry {dir_path}")
            menu_item = self._create_nautilus_item(dir_path)
            menu.append(menu_item)

        return menu

    def _create_nautilus_item(self, dir_path: str) -> Nautilus.MenuItem:
        """Creates the 'Open in VS Code' menu item."""
        item = Nautilus.MenuItem(
            name="VSCodeNautilus::open_in_vscode",
            label=gettext("Open in VS Code"),
            tip=gettext("Open this folder in VS Code"),
        )
        logging.debug(f"Created item with path {dir_path}")

        item.connect("activate", self._nautilus_run, dir_path)
        logging.debug("Connect trigger to menu item")

        return item

    def is_native(self):
        if shutil.which("code"):
            return "code"
        if shutil.which("codium"):
            return "codium"
        return None

    def _nautilus_run(self, menu, path):
        """'Open in VS Code' menu item callback."""
        native = self.is_native()
        logging.debug(f"Calling command: {native}")
        logging.debug(f"Opening path: {path}")
        
        if native:
            args = [native, path]
        else:
            args = ["/usr/bin/flatpak", "run", FLATPAK_NAME, path]

        subprocess.Popen(args, cwd=path)

    def get_abs_path(self, fileInfo: Nautilus.FileInfo):
        return fileInfo.get_location().get_path()

    def only_one_file_info(self, files: list[Nautilus.FileInfo]):
        return len(files) == 1
