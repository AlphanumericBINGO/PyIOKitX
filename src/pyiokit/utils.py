import os
import sys
import shutil
import secrets
import string
import textwrap
from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")


class Utils:
    """Provides general-purpose utilities for CLI applications."""

    # TERMINAL

    @staticmethod
    def clear() -> None:
        """Clear the terminal screen.

        Uses the appropriate system command depending on the operating system.
        """
        os.system("cls" if os.name == "nt" else "clear")

    @staticmethod
    def get_terminal_size() -> tuple[int, int]:
        """Get the current terminal dimensions.

        Returns:
            A tuple containing the terminal width and height, in characters.
        """
        size = shutil.get_terminal_size()
        return size.columns, size.lines

    @staticmethod
    def is_terminal() -> bool:
        """Check whether standard output is connected to a terminal.

        Returns:
            True if stdout is connected to a terminal, otherwise False.
        """
        return sys.stdout.isatty()

    @staticmethod
    def supports_color() -> bool:
        """Check whether the current environment likely supports colour.

        Checks whether stdout is a terminal, whether the NO_COLOR environment
        variable is present and whether TERM is set to "dumb".

        Returns:
            True if colour is likely supported, otherwise False.
        """
        return (
            sys.stdout.isatty()
            and "NO_COLOR" not in os.environ
            and os.environ.get("TERM") != "dumb"
        )

    # FORMATTING

    @staticmethod
    def format_bytes(size: int, precision: int = 2) -> str:
        """Convert a byte count into a human-readable size.

        Uses binary units, where each unit represents 1024 of the previous one.

        Args:
            size: Number of bytes to convert. Must be non-negative.
            precision: Number of decimal places in the result.

        Returns:
            A formatted string using B, KB, MB, GB, TB or PB.

        Raises:
            ValueError: If size is negative.
        """
        if size < 0:
            raise ValueError("size cannot be negative.")

        units = ("B", "KB", "MB", "GB", "TB", "PB")
        value = float(size)

        for unit in units:
            if value < 1024 or unit == units[-1]:
                return f"{value:.{precision}f} {unit}"
            value /= 1024

    @staticmethod
    def format_duration(seconds: float) -> str:
        """Convert a duration in seconds into a readable format.

        Args:
            seconds: Duration to convert. Must be non-negative.

        Returns:
            A formatted duration using hours, minutes and seconds.

        Raises:
            ValueError: If seconds is negative.
        """
        if seconds < 0:
            raise ValueError("seconds cannot be negative.")

        seconds = int(seconds)
        hours, remainder = divmod(seconds, 3600)
        minutes, seconds = divmod(remainder, 60)

        parts = []
        if hours:
            parts.append(f"{hours}h")
        if minutes:
            parts.append(f"{minutes}m")
        if seconds or not parts:
            parts.append(f"{seconds}s")

        return " ".join(parts)

    @staticmethod
    def truncate(text: str, length: int, suffix: str = "...") -> str:
        """Shorten text to a specified maximum length.

        Appends a suffix when the original text exceeds the maximum length.

        Args:
            text: Text to shorten.
            length: Maximum output length.
            suffix: String appended to shortened text.

        Returns:
            The original text if it fits, otherwise the truncated text.

        Raises:
            ValueError: If length is negative.
        """
        if length < 0:
            raise ValueError("length cannot be negative.")

        if len(text) <= length:
            return text

        if length <= len(suffix):
            return suffix[:length]

        return text[:length - len(suffix)] + suffix

    @staticmethod
    def wrap_text(text: str, width: int = 80) -> str:
        """Wrap text so that lines do not exceed the specified width.

        Args:
            text: Text to wrap.
            width: Maximum line width in characters.

        Returns:
            The wrapped text.

        Raises:
            ValueError: If width is less than 1.
        """
        if width < 1:
            raise ValueError("width must be greater than 0.")

        return textwrap.fill(text, width=width)

    # GENERAL HELPERS

    @staticmethod
    def random_string(length: int = 12, alphabet: str = string.ascii_letters + string.digits) -> str:
        """Generate a cryptographically secure random string.

        Uses the secrets module to select characters randomly.

        Args:
            length: Number of characters to generate.
            alphabet: Characters that can appear in the result.

        Returns:
            A randomly generated string.

        Raises:
            ValueError: If length is negative or alphabet is empty.
        """
        if length < 0:
            raise ValueError("length cannot be negative.")
        if not alphabet:
            raise ValueError("alphabet cannot be empty.")

        return "".join(secrets.choice(alphabet) for _ in range(length))

    @staticmethod
    def clamp(value: float, minimum: float, maximum: float) -> float:
        """Constrain a value to a specified inclusive range.

        Args:
            value: Value to constrain.
            minimum: Lower boundary.
            maximum: Upper boundary.

        Returns:
            The value restricted to the specified range.

        Raises:
            ValueError: If minimum exceeds maximum.
        """
        if minimum > maximum:
            raise ValueError("minimum cannot exceed maximum.")

        return max(minimum, min(value, maximum))

    @staticmethod
    def flatten(items: Iterable) -> list:
        """Flatten nested lists and tuples into a single list.

        Only lists and tuples are recursively flattened. Other iterable
        objects are treated as individual elements.

        Args:
            items: Iterable containing elements or nested lists and tuples.

        Returns:
            A flattened list containing the original elements.
        """
        result = []

        for item in items:
            if isinstance(item, (list, tuple)):
                result.extend(Utils.flatten(item))
            else:
                result.append(item)

        return result

    @staticmethod
    def unique(items: Iterable[T]) -> list[T]:
        """Remove duplicate elements while preserving their original order.

        Elements must be hashable because a set is used to track duplicates.

        Args:
            items: Iterable of elements to process.

        Returns:
            A list containing only the first occurrence of each element.

        Raises:
            TypeError: If an element is unhashable.
        """
        result = []
        seen = set()

        for item in items:
            if item not in seen:
                seen.add(item)
                result.append(item)

        return result