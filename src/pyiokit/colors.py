from rich.color import Color as RichColor, ColorParseError, ANSI_COLOR_NAMES
from rich.color_triplet import ColorTriplet
from rich._palettes import EIGHT_BIT_PALETTE, STANDARD_PALETTE

WIKI_LINKS: dict[str, str] = {
    "ansi": "https://en.wikipedia.org/wiki/ANSI_escape_code",
    "rgb": "https://en.wikipedia.org/wiki/RGB_color_model",
    "hex": "https://en.wikipedia.org/wiki/Web_colors#Hex_triplet",
    "rich": "https://rich.readthedocs.io/en/stable/index.html",
}


class Color:
    """Represent and convert colours using Rich's colour system.

    Supports ANSI colour names, 8-bit ANSI codes, Rich colour strings,
    hexadecimal strings and RGB tuples.

    Attributes:
        rgb: The colour represented as an (R, G, B) tuple.
        ansi_code: The original 8-bit ANSI colour code, if available.
    """

    def __init__(self, value: str | int | tuple[int, int, int]):
        """Create a Color object from a supported colour representation.

        Args:
            value: Colour specified as an ANSI name, integer from 0 to 255,
                Rich colour string, hexadecimal string or RGB tuple.

        Raises:
            TypeError: If value has an unsupported type.
            ValueError: If the colour value is invalid or outside its
                permitted range.
        """
        if isinstance(value, int):
            if not 0 <= value <= 255:
                raise ValueError(f"ANSI color code must be between 0 and 255, got {value}.")
            raw_str = f"color({value})"
        elif isinstance(value, tuple):
            if len(value) != 3 or not all(isinstance(c, int) and 0 <= c <= 255 for c in value):
                raise ValueError(f"RGB tuple must contain 3 integers between 0 and 255, got {value!r}.")
            raw_str = f"rgb({value[0]},{value[1]},{value[2]})"
        elif isinstance(value, str):
            raw_str = value.strip().lower()
        else:
            raise TypeError("Color must be an ANSI name, 0-255 int, 'color(N)', hex string, or (r, g, b) tuple.")

        try:
            self._rich_color = RichColor.parse(raw_str)
        except ColorParseError as exc:
            raise ValueError(f"Invalid Rich/ANSI color: {value!r}") from exc

        triplet: ColorTriplet = self._rich_color.get_truecolor()
        self.rgb: tuple[int, int, int] = (triplet.red, triplet.green, triplet.blue)
        self.ansi_code: int | None = self._rich_color.number

    def to_hex(self) -> str:
        """Convert the colour to a hexadecimal string.

        Returns:
            A six-digit hexadecimal colour string beginning with '#'.
        """
        r, g, b = self.rgb
        return f"#{r:02x}{g:02x}{b:02x}"

    def to_rgb(self) -> tuple[int, int, int]:
        """Return the colour as an RGB tuple.

        Returns:
            A tuple containing the red, green and blue components,
            each ranging from 0 to 255.
        """
        return self.rgb

    def to_rgb_str(self) -> str:
        """Convert the colour to a formatted RGB string.

        Returns:
            An RGB string in the format 'rgb(r,g,b)'.
        """
        r, g, b = self.rgb
        return f"rgb({r},{g},{b})"

    def to_ansi_code(self) -> int:
        """Convert the colour to an 8-bit ANSI colour code.

        Returns the original ANSI code when available. Otherwise, Rich
        approximates the colour using the nearest supported 8-bit colour.

        Returns:
            An integer between 0 and 255.
        """
        if self.ansi_code is not None:
            return self.ansi_code
        return self._rich_color.downgrade(system=2).number

    def to_ansi_name(self) -> str:
        """Find the closest standard ANSI colour name.

        Returns the original name when it is already a recognised ANSI
        colour name. Otherwise, compares RGB distances against the
        available ANSI palette.

        Returns:
            The exact or closest matching ANSI colour name.
        """
        if self._rich_color.name in ANSI_COLOR_NAMES:
            return self._rich_color.name
        r, g, b = self.rgb
        best_name = "white"
        best_dist = float("inf")
        for name, code in ANSI_COLOR_NAMES.items():
            triplet = STANDARD_PALETTE[code] if code < 16 else EIGHT_BIT_PALETTE[code]
            dist = (r - triplet.red) ** 2 + (g - triplet.green) ** 2 + (b - triplet.blue) ** 2
            if dist < best_dist:
                best_dist = dist
                best_name = name
        return best_name

    def to_ansi_str(self) -> str:
        """Convert the colour to Rich's 8-bit ANSI string format.

        Returns:
            A string in the format 'color(N)', where N is the ANSI code.
        """
        return f"color({self.to_ansi_code()})"

    def to_ansi_escape(self, background: bool = False) -> str:
        """Generate a raw 24-bit ANSI escape sequence.

        Args:
            background: If True, generate a background colour sequence.
                Otherwise, generate a foreground colour sequence.

        Returns:
            An ANSI escape sequence using the colour's RGB components.
        """
        r, g, b = self.rgb
        layer = 48 if background else 38
        return f"\x1b[{layer};2;{r};{g};{b}m"

    def to_rich(self) -> str:
        """Return the colour in Rich-compatible string format.

        Returns:
            Rich's native colour name or representation.
        """
        return self._rich_color.name

    # --- Reference / Wiki Enquiry ---

    @staticmethod
    def wiki(topic: str | None = None) -> str | dict[str, str]:
        """Retrieve reference links for colour-related topics.

        Args:
            topic: Optional topic to look up. Supported topics are
                'ansi', 'rgb', 'hex' and 'rich'. If omitted, all links
                are returned.

        Returns:
            A dictionary containing all reference links, or a single
            URL when a topic is specified.

        Raises:
            ValueError: If the requested topic is not recognised.
        """
        if topic is None:
            return dict(WIKI_LINKS)
        key = topic.strip().lower()
        if key not in WIKI_LINKS:
            raise ValueError(f"Unknown topic {topic!r}. Choose from: {', '.join(WIKI_LINKS)}")
        return WIKI_LINKS[key]

    @staticmethod
    def list_ansi_names() -> list[str]:
        """List all available standard Rich ANSI colour names.

        Returns:
            A list of colour names sorted by their associated
            8-bit ANSI colour code.
        """
        return [name for name, _ in sorted(ANSI_COLOR_NAMES.items(), key=lambda item: item[1])]

    def __eq__(self, other: object) -> bool:
        """Compare two Color objects by their RGB values.

        Args:
            other: Object to compare against.

        Returns:
            True if both objects represent the same RGB colour.
            NotImplemented if the other object is not a Color.
        """
        if isinstance(other, Color):
            return self.rgb == other.rgb
        return NotImplemented

    def __str__(self) -> str:
        """Return the Rich-compatible colour representation."""
        return self.to_rich()

    def __repr__(self) -> str:
        """Return a detailed representation of the Color object."""
        return f"Color(rgb={self.rgb}, hex={self.to_hex()!r}, ansi={self.to_ansi_name()!r})"