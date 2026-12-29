from .printer import Printer
from .colors import Color
from .ascii import Ascii
from .utils import Utils
from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("pyiokitx")
except PackageNotFoundError:
    __version__ = "unknown"


def main():
    printer = Printer(True)
    ascii_art = Ascii()

    purple = Color("#9B5DE5")
    blue = Color("#00BBF9")

    printer.banner("PYIOKITX")
    printer.printl("WELCOME TO PYIOKITX!", purple)
    printer.printl(f"Version: {__version__}", blue)
    printer.divider()

    printer.printl(
        "A Python toolkit for building colourful, "
        "interactive and feature-rich CLI applications."
    )
    printer.divider()

    printer.printl('Made by Om Patel, the documentation is out! Find it at pyiokit.readthedocs.io', Color("#1AFF00"))

    while True:
        choice = printer.choose(
            "What would you like to explore?",
            [
                "ASCII Art",
                "Colour Tools",
                "Terminal Information",
                "About PyIOKitX",
                "Exit"
            ]
        )

        if choice == "ASCII Art":
            ascii_art.print_ascii("PYIOKITX", color=Color("#235485"))

        elif choice == "Colour Tools":
            printer.banner('CONVERSIONS', Color('#eef121'), Color("#113B64"))
            printer.printl("Purple: " + purple.to_hex(), purple)
            printer.printl("Blue: " + blue.to_hex(), blue)

        elif choice == "Terminal Information":
            width, height = Utils.get_terminal_size()
            printer.printl(f"Terminal width: {width}")
            printer.printl(f"Terminal height: {height}")
            printer.printl(
                f"Colour support: {Utils.supports_color()}"
            )

        elif choice == "About PyIOKitX":
            printer.printl("PyIOKitX - Python CLI Toolkit")
            printer.printl(f"Version: {__version__}")
            printer.printl("Built for interactive CLI development.")

        elif choice == "Exit":
            printer.printl("Thanks for using PyIOKitX!", purple)
            break


if __name__ == "__main__":
    main()