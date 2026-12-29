from importlib.metadata import version, PackageNotFoundError

from .printer import Printer
from .colors import Color
from .ascii import Ascii
from .fun import Fun, Category
from .utils import Utils
from .system import System
from .network import Network
from .logger import Logger, LogStatus

try:
    __version__ = version("pyiokitx")
except PackageNotFoundError:
    __version__ = "unknown"

__all__ = [
    "Printer",
    "Color",
    "Ascii",
    "Fun",
    "Category",
    "Utils",
    "System",
    "Network",
    "Logger",
    "LogStatus",
    "__version__",

]