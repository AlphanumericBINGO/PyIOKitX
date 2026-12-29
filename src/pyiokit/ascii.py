from __future__ import annotations

from pyfiglet import Figlet, FigletFont, FontNotFound
from rich.console import Console
from rich.text import Text
from rich.style import Style
import art as art_lib

from .colors import Color


_console = Console()
_font_cache: dict[tuple[str, int, str], Figlet] = {}

PRESETS: dict[str, str] = {
    "default": "slant",
    "block": "ansi_shadow",
    "retro": "doom",
    "clean": "small",
    "cyber": "cybermedium",
}


class Ascii:
    """Provides utilities for printing styled ASCII text and illustrations."""

    @staticmethod
    def _style(color: Color, bold: bool = True, dim: bool = False) -> Style:
        """Create a Rich style from a PyIOKitX Color.

        Args:
            color: The colour to apply.
            bold: Whether the output should be bold.
            dim: Whether the output should be dimmed.

        Returns:
            A configured Rich Style object.
        """
        return Style(color=color.to_rich(), bold=bold, dim=dim)

    @staticmethod
    def print_ascii(text: str, font: str = "default", color: Color = Color("cyan"), bold: bool = True, justify: str = "left", width: int | None = None, gradient: list[Color] | None = None) -> None:
        """Print large ASCII text using pyfiglet.

        Supports predefined font presets, custom fonts, colours,
        text justification and line-based colour gradients.

        Args:
            text: The text to convert into ASCII art.
            font: A font name or preset name.
                Available presets: default, block, retro, clean and cyber.
            color: The colour used when no gradient is supplied.
            bold: Whether the output should be bold.
            justify: Text alignment (left, center or right).
            width: Maximum rendering width. Defaults to terminal width.
            gradient: Optional list of colours applied line by line.

        Raises:
            TypeError: If text is not a string.
            ValueError: If width is less than 1.
        """
        if not isinstance(text, str):
            raise TypeError("text must be a string.")

        max_width = width if width is not None else _console.width
        if max_width < 1:
            raise ValueError("width must be greater than 0.")

        resolved_font = PRESETS.get(font, font)
        cache_key = (resolved_font, max_width, justify)

        if cache_key not in _font_cache:
            try:
                _font_cache[cache_key] = Figlet(
                    font=resolved_font,
                    width=max_width,
                    justify=justify
                )
            except FontNotFound:
                _font_cache[cache_key] = Figlet(
                    font="standard",
                    width=max_width,
                    justify=justify
                )

        rendered = _font_cache[cache_key].renderText(text).rstrip("\n")

        if gradient:
            lines = rendered.splitlines()
            for i, line in enumerate(lines):
                shade = gradient[i % len(gradient)]
                _console.print(Text(line, style=Ascii._style(shade, bold=bold)))
        else:
            _console.print(Text(rendered, style=Ascii._style(color, bold=bold)))

    @staticmethod
    def icon(name: str, color: Color = Color("yellow"), bold: bool = True, count: int = 1) -> None:
        """Print an ASCII illustration from the art library.

        Args:
            name: Name of the illustration to display.
            color: Colour of the illustration.
            bold: Whether the illustration should be bold.
            count: Number of illustrations to generate.

        Raises:
            ValueError: If count is less than 1.
            art_lib.ArtError: If the requested illustration is unavailable.
        """
        if count < 1:
            raise ValueError("count must be at least 1.")

        graphic = art_lib.art(name, number=count)
        _console.print(Text(graphic, style=Ascii._style(color, bold=bold)))

    @staticmethod
    def line(char: str = "─", length: int | None = None, color: Color = Color("white"), dim: bool = True) -> None:
        """Print a horizontal divider across the terminal.

        Args:
            char: Character used to construct the divider.
            length: Number of characters to print. Defaults to terminal width.
            color: Colour of the divider.
            dim: Whether the divider should appear dimmed.

        Raises:
            ValueError: If char is empty or length is less than 1.
        """
        if not char:
            raise ValueError("char cannot be empty.")

        line_len = length if length is not None else _console.width

        if line_len < 1:
            raise ValueError("length must be greater than 0.")

        _console.print(
            Text(char * line_len, style=Ascii._style(color, bold=False, dim=dim))
        )

    @staticmethod
    def fonts(search: str = "") -> list[str]:
        """Get available pyfiglet fonts.

        Args:
            search: Optional keyword used to filter font names.
                Matching is case-insensitive.

        Returns:
            A sorted list of available font names matching the search.
            Returns all available fonts when search is empty.
        """
        all_fonts = sorted(FigletFont.getFonts())

        if search:
            return [name for name in all_fonts if search.lower() in name.lower()]

        return all_fonts