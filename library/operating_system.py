import platform
from enum import Enum, auto


class OS(Enum):
    WINDOWS = auto()
    LINUX = auto()
    MACOS = auto()
    UNKNOWN = auto()


def get_running_os() -> OS:
    match platform.system():
        case "Windows":
            return OS.WINDOWS
        case "Linux":
            return OS.LINUX
        case "Darwin":
            return OS.MACOS
        case _:
            return OS.UNKNOWN
