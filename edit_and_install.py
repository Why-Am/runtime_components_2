"""Script that opens a given config file in the configured text editor, then installs the config."""

import subprocess
from sys import argv, exit

from configuration import LINUX_EDITOR, MACOS_EDITOR, WINDOWS_EDITOR
from library.operating_system import OS, get_running_os

USAGE = "USAGE: edit_and_install.py [path to config file]"

if len(argv) != 2:
    exit(f"Error: need path to config file\n{USAGE}")

config_path = argv[1]

current_os = get_running_os()

if current_os == OS.UNKNOWN:
    exit(f"Error: your operating system is not supported.\n{USAGE}")

match current_os:
    case OS.WINDOWS:
        editor = WINDOWS_EDITOR
    case OS.LINUX:
        editor = LINUX_EDITOR
    case OS.MACOS:
        editor = MACOS_EDITOR

subprocess.run([editor, config_path], check=False)

