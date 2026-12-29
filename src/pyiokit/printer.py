# src/pyiokit/printer.py

from .fun import Fun
from rich.console import Console
from rich.text import Text
from rich.table import Table
from rich.style import Style
from rich.align import Align
from rich.padding import Padding
from rich.prompt import Prompt, Confirm
from string import punctuation
from time import sleep
from .colors import Color
import questionary

Header = list[str]
data = list[list[str]]
StyleSpec = tuple[Color, str] | Color


class _Status:
    """Provide styled status messages through a Printer instance.

    Attributes:
        show_icons: Whether status messages should include their
            corresponding symbols.
    """

    def __init__(self, printer: "Printer", show_icons: bool = False):
        """Initialise the status message helper.

        Args:
            printer: Printer instance used to display messages.
            show_icons: Whether to display an icon before each message.
        """
        self._printer = printer
        self.show_icons = show_icons

    def _emit(self, text: str, icon: str, styles: StyleSpec, bg: Color | None = None) -> None:
        """Display a formatted status message.

        Args:
            text: Message to display.
            icon: Symbol associated with the status.
            styles: Text colour and optional Rich text style.
            bg: Optional background colour.
        """
        prefix = f"{icon} " if self.show_icons else ""
        self._printer.printl(f"{prefix}{text}", styles=styles, bg=bg)

    def success(self, text: str) -> None:
        """Display a green success message.

        Args:
            text: Success message to display.
        """
        self._emit(text, "\u2714", (Color("green"), "bold"))

    def error(self, text: str) -> None:
        """Display a red error message.

        Args:
            text: Error message to display.
        """
        self._emit(text, "\u2716", (Color("red"), "bold"))

    def warning(self, text: str) -> None:
        """Display a yellow warning message.

        Args:
            text: Warning message to display.
        """
        self._emit(text, "\u26a0", (Color("yellow"), "bold"))

    def info(self, text: str) -> None:
        """Display a cyan informational message.

        Args:
            text: Information to display.
        """
        self._emit(text, "\u24d8", (Color("cyan"), "bold"))

    def debug(self, text: str) -> None:
        """Display a dimmed debug message.

        Args:
            text: Debug information to display.
        """
        self._emit(text, "\u2699", (Color("white"), "dim"))

    def critical(self, text: str) -> None:
        """Display a critical message with a red background.

        Args:
            text: Critical message to display.
        """
        self._emit(text, "\u26a0\ufe0e", (Color("white"), "bold"), bg=Color("red"))


class Printer:
    """A colourful terminal printing and interaction toolkit.

    Provides styled output, banners, dividers, prompts, interactive
    selection menus, status messages and formatted tables.

    Attributes:
        status: Helper for displaying success, error, warning,
            informational, debug and critical messages.
        fun: Fun utilities associated with this Printer instance.
    """

    def __init__(self, icons: bool = False):
        """Initialise the Printer.

        Args:
            icons: Whether status messages should include icons.
        """
        self._console = Console()
        self.status = _Status(self, show_icons=icons)
        self.fun = Fun()

    def _build_style(self, styles: StyleSpec = (Color("white"), ""), bg: Color | None = None) -> Style:
        """Build a Rich Style from a colour and optional text style.

        Args:
            styles: Either a Color object or a tuple containing a Color
                and a Rich style string.
            bg: Optional background colour.

        Returns:
            A Rich Style combining the specified foreground,
            background and text formatting.
        """
        if isinstance(styles, tuple):
            color, text_style = styles
        else:
            color, text_style = styles, ""
        base = Style.parse(text_style) if text_style.strip() else Style()
        return base + Style(color=color.to_rich(), bgcolor=bg.to_rich() if bg else None)

    def printl(self, text: str, styles: StyleSpec = (Color("white"), ""), justify: str = "left", width: int | None = None, bg: Color | None = None) -> None:
        """Print styled text to the terminal.

        Supports foreground colours, Rich text styles, background colours,
        justification and optional output width. ANSI escape sequences
        contained in the input are interpreted.

        Args:
            text: Text to display.
            styles: Text colour or a (Color, style) tuple.
            justify: Text alignment, such as 'left', 'center' or 'right'.
            width: Optional output width. Defaults to the terminal width.
            bg: Optional background colour.
        """
        max_width = width or self._console.width
        style = self._build_style(styles, bg=bg)
        renderable = Text.from_ansi(text, style=style) if "\x1b[" in text else Text(text, style=style)
        self._console.print(renderable, justify=justify, width=max_width)

    def banner(self, text: str, styles: StyleSpec = (Color("white"), "bold"), background: Color = Color("blue"), pad: tuple[int, int] = (1, 2)) -> None:
        """Display a full-width banner with centred text.

        Args:
            text: Banner text.
            styles: Foreground colour and optional text formatting.
            background: Banner background colour.
            pad: Vertical and horizontal padding around the text.
        """
        style = self._build_style(styles, bg=background)
        content = Padding(Align.center(text), pad=pad, style=style)
        self._console.print(content)

    def divider(self, title: str = "", styles: StyleSpec = (Color("white"), "dim")) -> None:
        """Display a horizontal divider across the terminal.

        An optional title is placed in the divider.

        Args:
            title: Optional text displayed within the divider.
            styles: Divider colour and optional Rich text style.
        """
        self._console.rule(title, style=self._build_style(styles))

    def typewriter(self, text: str, delay: float = 0.05, styles: StyleSpec = (Color("white"), "")) -> None:
        """Print text character by character with a typewriter effect.

        Punctuation receives twice the normal delay.

        Args:
            text: Text to display.
            delay: Delay in seconds between ordinary characters.
            styles: Text colour and optional Rich text style.
        """
        style = self._build_style(styles)
        for char in text:
            self._console.print(char, end="", style=style)
            self._console.file.flush()
            sleep(delay) if char not in punctuation else sleep(delay * 2)
        self._console.print()

    def ask(self, question: str, default: str | None = None, password: bool = False, styles: StyleSpec = (Color("cyan"), "bold")) -> str:
        """Prompt the user to enter text.

        Args:
            question: Prompt displayed to the user.
            default: Optional default response.
            password: Whether to mask the entered text.
            styles: Prompt colour and optional Rich text style.

        Returns:
            The text entered by the user.
        """
        prompt_text = Text(question, style=self._build_style(styles))
        return Prompt.ask(prompt_text, default=default, password=password, console=self._console)

    def confirm(self, question: str, default: bool = False, styles: StyleSpec = (Color("yellow"), "bold")) -> bool:
        """Ask the user a yes-or-no confirmation question.

        Args:
            question: Confirmation question.
            default: Default response if the user submits without choosing.

        Returns:
            True if confirmed, otherwise False.
        """
        prompt_text = Text(question, style=self._build_style(styles))
        return Confirm.ask(prompt_text, default=default, console=self._console)

    def choose(self, question: str, choices: list[str], default: str | None = None, styles: StyleSpec = (Color("cyan"), "bold")) -> str:
        """Prompt the user to select one option from a list.

        Args:
            question: Question displayed to the user.
            choices: Valid choices.
            default: Optional default choice.
            styles: Prompt colour and optional Rich text style.

        Returns:
            The selected choice.
        """
        prompt_text = Text(question, style=self._build_style(styles))
        return Prompt.ask(prompt_text, choices=choices, default=default, console=self._console)

    def pause(self, message: str = "Press Enter to continue...", styles: StyleSpec = (Color("white"), "dim")) -> None:
        """Pause execution until the user presses Enter.

        Args:
            message: Message displayed while waiting.
            styles: Message colour and optional Rich text style.
        """
        prompt_text = Text(message, style=self._build_style(styles))
        Prompt.ask(prompt_text, console=self._console, default="", show_default=False)

    def print_codes(self) -> None:
        """Display clickable reference links for colour standards.

        Prints links for ANSI, RGB, hexadecimal and Rich colour
        documentation using Rich's terminal hyperlink support.
        """
        for topic, url in Color.wiki().items():
            link_text = Text.assemble((f"{topic.upper()} Reference: ", self._build_style((Color("cyan"), "bold"))), (url, Style(color="blue", underline=True, link=url)))
            self._console.print(link_text)

    def select(self, question: str, choices: list[str], default: str | None = None) -> str:
        """Display an interactive arrow-key selection menu.

        Args:
            question: Question displayed above the menu.
            choices: Available options.
            default: Optional initially selected choice.

        Returns:
            The selected option, or an empty string if the prompt
            is cancelled.
        """
        return questionary.select(question, choices=choices, default=default).ask() or ""

    def multi_select(self, question: str, choices: list[str]) -> list[str]:
        """Display an interactive checkbox selection menu.

        Users can select multiple options using Space and confirm
        their selection using Enter.

        Args:
            question: Question displayed above the menu.
            choices: Available options.

        Returns:
            A list of selected options, or an empty list if cancelled.
        """
        return questionary.checkbox(question, choices=choices).ask() or []

    def path(self, question: str, only_directories: bool = False) -> str:
        """Prompt the user to select or enter a filesystem path.

        Supports interactive path completion using Tab.

        Args:
            question: Prompt displayed to the user.
            only_directories: Whether to restrict selection to directories.

        Returns:
            The selected path, or an empty string if cancelled.
        """
        return questionary.path(question, only_directories=only_directories).ask() or ""

    def _normalise_table_data(self, data, headers=None, show_index=False):
        """Convert supported data structures into table headers and rows.

        Supports:
            - Pandas DataFrames and Series.
            - NumPy one-dimensional and two-dimensional arrays.
            - Dictionaries, lists and tuples.
            - Ordinary iterables of values.

        Args:
            data: Data to convert into table rows.
            headers: Optional column headers.
            show_index: Whether to include Pandas indexes as a column.

        Returns:
            A tuple containing a list of string headers and a list
            of rows, with every value converted to a string.

        Raises:
            ValueError: If a NumPy array has more than two dimensions.
        """
        import numpy as np
        import pandas as pd

        # Pandas DataFrame
        if isinstance(data, pd.DataFrame):
            headers = [str(col) for col in data.columns]

            rows = data.astype(object).values.tolist()

            if show_index:
                headers.insert(0, "Index")
                rows = [
                    [str(index), *row]
                    for index, row in zip(data.index, rows)
                ]

        # Pandas Series
        elif isinstance(data, pd.Series):
            headers = [str(data.name or "Value")]

            rows = [[value] for value in data.tolist()]

            if show_index:
                headers.insert(0, "Index")
                rows = [
                    [str(index), *row]
                    for index, row in zip(data.index, rows)
                ]

        # NumPy ndarray
        elif isinstance(data, np.ndarray):
            if data.ndim == 1:
                rows = [[value] for value in data.tolist()]
                headers = headers or ["Value"]

            elif data.ndim == 2:
                rows = data.tolist()
                headers = headers or [
                    f"Column {i + 1}" for i in range(data.shape[1])
                ]

            else:
                raise ValueError("Only 1D and 2D NumPy arrays are supported.")

        # Normal Python data
        else:
            rows = list(data)

            if rows and isinstance(rows[0], dict):
                headers = headers or list(rows[0].keys())
                rows = [
                    [row.get(header, "") for header in headers]
                    for row in rows
                ]

            elif rows and not isinstance(rows[0], (list, tuple)):
                rows = [[value] for value in rows]
                headers = headers or ["Value"]

            else:
                rows = [list(row) for row in rows]
                headers = headers or [
                    f"Column {i + 1}" for i in range(len(rows[0]))
                ] if rows else []

        return (
            [str(header) for header in headers],
            [[str(value) for value in row] for row in rows]
        )

    def table(
        self,
        data,
        headers=None,
        title=None,
        show_index=False,
        show_lines=False
    ) -> None:
        """Display structured data as a formatted Rich table.

        Supports Pandas DataFrames and Series, NumPy arrays,
        dictionaries and ordinary Python iterables.

        Args:
            data: Data to display.
            headers: Optional column headers. Automatically generated
                when not provided.
            title: Optional title displayed above the table.
            show_index: Whether to include Pandas indexes in the table.
            show_lines: Whether to display horizontal lines between rows.

        Raises:
            ValueError: If a NumPy array has more than two dimensions
                or a row contains a different number of values than
                there are headers.
        """
        headers, rows = self._normalise_table_data(
            data,
            headers=headers,
            show_index=show_index
        )

        table = Table(
            title=title,
            show_lines=show_lines,
            header_style="bold cyan",
            border_style="blue"
        )

        for header in headers:
            table.add_column(header)

        for row in rows:
            if len(row) != len(headers):
                raise ValueError("All rows must have the same number of columns.")

            table.add_row(*row)

        self._console.print(table)
        return