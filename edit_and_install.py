"""Script that opens a given config file in the configured text editor, then installs the config."""

from sys import argv, exit

USAGE = "USAGE: edit_and_install.py [path to config file]"

if len(argv) != 2:
    exit(f"Error: need path to config file\n{USAGE}")

config_path = argv[1]