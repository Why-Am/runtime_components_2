"""Script that opens a given config file in the configured text editor, then installs the config."""

import subprocess
from pathlib import Path
from sys import argv, exit

from configuration import (
    INSTALLATION_CONFIGS,
    LINUX_EDITOR,
    MACOS_EDITOR,
    WINDOWS_EDITOR,
)
from library.installation import CONFIGS_DIR_PATH, InstallException, install_config
from library.installation_config_class import InstallationConfig
from library.operating_system import OS, get_running_os

USAGE = "USAGE: edit_and_install.py [path to config file in project]"


def main():
    current_os = get_running_os()

    if current_os == OS.UNKNOWN:
        exit(f"Error: your operating system is not supported.\n{USAGE}")

    if len(argv) != 2:
        exit(f"Error: need path to config file\n{USAGE}")

    config_path_str = argv[1]
    config_path = Path(config_path_str)
    if config_path.parent.absolute() != CONFIGS_DIR_PATH.absolute():
        exit(
            f"Error: the file you are trying to edit is not in the project's configs directory\n{USAGE}"
        )
    config_filename = config_path.name
    installation_config = _get_installation_config_by_filename(config_filename)
    if installation_config is None:
        exit(
            f"Error: the config you are trying to edit is not configured in configuration.py.\n{USAGE}"
        )

    match current_os:
        case OS.WINDOWS:
            editor = WINDOWS_EDITOR
        case OS.LINUX:
            editor = LINUX_EDITOR
        case OS.MACOS:
            editor = MACOS_EDITOR

    subprocess.run([editor, config_path], check=False)

    try:
        install_config(installation_config, current_os)
    except InstallException as e:
        exit(f"Error installing: {e}\n{USAGE}")


def _get_installation_config_by_filename(filename: str) -> InstallationConfig | None:
    for config in INSTALLATION_CONFIGS:
        if config.filename == filename:
            return config
    return None


if __name__ == "__main__":
    main()
