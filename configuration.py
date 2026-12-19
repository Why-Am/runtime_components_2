"""Editable configuration for install.py"""

from pathlib import Path
from sys import exit

from library.installation_config_class import InstallationConfig

# For edit_and_install.py
WINDOWS_EDITOR = "nvim"
LINUX_EDITOR = "vim"
MACOS_EDITOR = "vim"

INSTALLATION_CONFIGS = (
    InstallationConfig(
        filename = "dummy.conf",
        windows_install_path = Path.home() / ".config" / "dummy" / "dummy.conf",
        linux_install_path = Path.home() / ".config" / "dummy" / "dummy.conf",
        macos_install_path = Path.home() / ".config" / "dummy" / "dummy.conf"
    ),
    InstallationConfig(
        filename = ".vimrc",
        windows_install_path = Path.home() / "AppData" / "Local" / "nvim" / "init.vim",
        linux_install_path = Path.home() / ".vimrc"
    ),
    InstallationConfig(
        filename = "Microsoft.PowerShell_profile.ps1",
        windows_install_path = Path.home() / "OneDrive" / "Documents" / "WindowsPowerShell" / "Microsoft.PowerShell_profile.ps1"
    ),
    InstallationConfig(
        filename = ".bashrc",
        linux_install_path = Path.home() / ".bashrc"
    ),
    InstallationConfig(
        filename = ".gdbinit",
        linux_install_path = Path.home() / ".gdbinit"
    ),
    InstallationConfig(
        filename = "kanata.kbd",
        windows_install_path = Path.home() / ".config" / "kanata" / "kanata.kbd"
    )
)

if __name__ == "__main__":
    exit("This file is meant to be edited, not ran")