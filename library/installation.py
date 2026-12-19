from enum import Enum, auto
from pathlib import Path

from library.installation_config_class import InstallationConfig
from library.operating_system import OS

CONFIGS_DIR_PATH = Path(__file__).parent.parent / "configs"


class InstallException(Exception):
    """Raised when there is a problem installing a config"""


class InstallResult(Enum):
    NO_INSTALL_PATH_FOR_CURRENT_OS = auto()
    USER_CHOSE_NOT_TO_INSTALL = auto()
    ALREADY_UP_TO_DATE = auto()
    SUCCESSFULLY_INSTALLED = auto()


def install_config(
    config: InstallationConfig, current_os: OS, dry_run=False
) -> InstallResult:
    assert current_os != OS.UNKNOWN
    match current_os:
        case OS.WINDOWS:
            install_path = config.windows_install_path
        case OS.LINUX:
            install_path = config.linux_install_path
        case OS.MACOS:
            install_path = config.macos_install_path

    if install_path is None:
        return InstallResult.NO_INSTALL_PATH_FOR_CURRENT_OS

    filepath = CONFIGS_DIR_PATH / config.filename
    if not filepath.exists():
        raise InstallException(
            f"could not find file '{config.filename}' at '{filepath}'"
        )
    if filepath.is_dir():
        raise InstallException(f"Error: '{filepath}' is a directory, not a file.")

    if config.filename != install_path.name:
        # To aid with cross-compatibility, the filename of the final installed file is allowed to
        # differ from that of the file stored in this repository.
        print(f"Installing '{config.filename}' as '{install_path.name}'...")
    else:
        print(f"Installing '{config.filename}'...")

    # Standardize on utf-8
    file_contents = filepath.read_text(encoding="utf-8")

    if install_path.is_file():
        if file_contents != install_path.read_text(encoding="utf-8"):
            # TODO prompt for now, but add backup capability later
            # This protects against accidentally overwriting an existing file that the user may not
            # have known about
            ans = input(
                f"Contents of the existing file at '{install_path}' differ from that of the file "
                + "being installed. Overwrite (y/n)? "
            )
            if ans.lower() != "y":
                print(f"'{config.filename}' not installed.")
                return InstallResult.USER_CHOSE_NOT_TO_INSTALL
        else:
            print("Already up to date.")
            return InstallResult.ALREADY_UP_TO_DATE
    else:
        if not dry_run:
            install_path.parent.mkdir(parents=True, exist_ok=True)

    if not dry_run:
        install_path.write_text(file_contents, encoding="utf-8")

    print(f"'{install_path.name}' installed.")
    return InstallResult.SUCCESSFULLY_INSTALLED
