"""Script that installs the config files"""

from sys import argv, exit, stderr

from configuration import INSTALLATION_CONFIGS
from library.installation import InstallException, InstallResult, install_config
from library.operating_system import OS, get_running_os

USAGE = "USAGE: install.py [--dry-run]"


dry_run = False
for arg in argv[1:]:
    if arg == "--dry-run":
        dry_run = True
    else:
        exit(f"Error: unrecognized argument '{arg}'\n{USAGE}")

if dry_run:
    print("Starting dry run (no files will be changed)...")

current_os = get_running_os()
if current_os == OS.UNKNOWN:
    exit(f"Error: your operating system is not supported.\n{USAGE}")

# A config is pending if it's not already up to date in its installed location.
# We want to keep track of these in particular because these are where issues may arise,
# e.g. missing source files, conflicts, failed writes.
pending_config_count = 0
successfully_installed_count = 0

for config in INSTALLATION_CONFIGS:
    try:
        install_result = install_config(config, current_os, dry_run)
    except InstallException as e:
        print(f"Error: {e}\n{USAGE}", file=stderr)
        continue

    match install_result:
        case InstallResult.SUCCESSFULLY_INSTALLED:
            pending_config_count += 1
            successfully_installed_count += 1
        case InstallResult.USER_CHOSE_NOT_TO_INSTALL:
            pending_config_count += 1
        case InstallResult.ALREADY_UP_TO_DATE:
            pass
        case InstallResult.NO_INSTALL_PATH_FOR_CURRENT_OS:
            pass

print("---")
if dry_run:
    print("Dry run result:")
else:
    print("Result:")
print(
    f"Installed {successfully_installed_count}/{pending_config_count} pending configs."
)
