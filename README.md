# PyIOKitX

**A Python toolkit for building colourful, interactive and feature-rich CLI applications.**

`PyIOKitX` brings together powerful Python libraries into one convenient interface, making it easier to create polished command-line applications without repeatedly writing boilerplate code.

## Features

- **Printer** – A versatile terminal printing and interaction system powered by [Rich](https://github.com/Textualize/rich).
- **Colours** – Simplified terminal colour management and styling.
- **Interactive Prompts** – Text input, confirmations, selection menus and multi-selection menus.
- **Data Tables** – Display Python collections, NumPy arrays and Pandas DataFrames directly in the terminal.
- **ASCII Art** – Generate decorative terminal text and artwork.
- **Fun** – Optional entertainment features, including jokes, Pokémon and cowsay.

## Installation

Install the core package using pip:

```bash
pip install pyiokitx
```

### Optional features

Install additional entertainment functionality:

```bash
pip install "pyiokitx[fun]"
```

## Quick Start

```python
from pyiokit import Printer, Color

printer = Printer(icons=True)

printer.banner("Welcome to PyIOKitX!")

printer.status.success("Application started")
printer.status.info("Loading configuration...")
printer.status.warning("Example warning")
printer.status.error("Example error")

printer.divider("User Input")

name = printer.ask("What is your name?")

printer.printl(
    f"Hello, {name}!",
    styles=(Color("cyan"), "bold")
)

if printer.confirm("Would you like to continue?"):
    printer.status.success("Continuing...")
else:
    printer.status.info("Exiting...")
```

## Printer

The `Printer` class provides a central interface for terminal output and interaction.

### Printing

```python
printer.printl(
    "Hello, World!",
    styles=(Color("green"), "bold")
)
```

### Banners

```python
printer.banner("pyiokit")
```

### Dividers

```python
printer.divider("Section Title")
```

### Typewriter Effect

```python
printer.typewriter(
    "Loading application...",
    delay=0.05
)
```

### Status Messages

```python
printer.status.success("Operation completed")
printer.status.error("Something went wrong")
printer.status.warning("Check your configuration")
printer.status.info("Application information")
printer.status.debug("Debug information")
printer.status.critical("Critical error")
```

### User Input

```python
name = printer.ask("Enter your name:")

password = printer.ask(
    "Enter your password:",
    password=True
)

confirmed = printer.confirm("Continue?")
```

### Selection Menus

```python
choice = printer.select(
    "Choose an option:",
    ["Option 1", "Option 2", "Option 3"]
)

choices = printer.multi_select(
    "Choose multiple options:",
    ["Python", "JavaScript", "TypeScript"]
)
```

### Path Selection

```python
path = printer.path("Select a file:")

directory = printer.path(
    "Select a directory:",
    only_directories=True
)
```

## Data Tables

`pyiokit` supports displaying different Python data structures using Rich tables.

Supported data formats include:

- Python lists, tuples and dictionaries.
- NumPy arrays.
- Pandas DataFrames and Series.

Example:

```python
import numpy as np
import pandas as pd

# NumPy
array = np.array([
    [10, 20],
    [30, 40]
])

printer.table(array)

# Pandas
df = pd.DataFrame({
    "Name": ["Alice", "Bob"],
    "Age": [15, 16]
})

printer.table(df)

# Python
data = [
    ["Alice", 15],
    ["Bob", 16]
]

printer.table(
    data,
    headers=["Name", "Age"]
)
```
## Logger

The `Logger` module in `PyIOKitX` is a wrapper around Python's powerful built-in `logging` library. It simplifies logging configuration while providing useful features for CLI applications.

**Features:**
- **Custom Logging Levels** – Register your own levels, such as `SUCCESS` or `NOTICE`.
- **Custom Formatting** – Configure timestamps, log levels, process information, thread information and more.
- **Console Logging** – Display log messages directly in the terminal.
- **File Logging** – Save logs to files.
- **Rotating File Logging** – Automatically rotate log files based on size or time.
- **Exception Logging** – Record exceptions alongside their tracebacks.
- **Multiple Handlers** – Send logs to different destinations with different logging levels.

**Usage:**

```python
from pyiokit import Logger, LogStatus

logger = Logger("MyApp", base_level=LogStatus.DEBUG)

logger.info("Application started")
logger.warning("Something needs attention")
logger.error("An error occurred")

logger.add_file("app.log")

logger.add_level("SUCCESS", 35)
logger.success("Application running successfully!")
```

## Fun

The optional `fun` extra provides additional entertainment features.

Install it with:

```bash
pip install "pyiokitx[fun]"
```

Features include:

- Pokémon-related functionality.
- Cowsay terminal messages.
- Random jokes using PyJokes.

Example:

```python
from pyiokit import Fun

print(Fun.joke())
```

# Dependencies

PyIOKitX uses a range of Python libraries to provide its functionality.

| Package / Module | Purpose |
|---|---|
| [Rich](https://github.com/Textualize/rich) | Terminal formatting and rendering |
| [Questionary](https://github.com/tmbo/questionary) | Interactive terminal prompts |
| [NumPy](https://numpy.org/) | Numerical data handling |
| [Pandas](https://pandas.pydata.org/) | Data manipulation |
| [Typer](https://typer.tiangolo.com/) | CLI application development |
| [PyFiglet](https://github.com/pwaller/pyfiglet) | ASCII text generation |
| [Art](https://github.com/sepandhaghighi/art) | ASCII artwork |
| [Requests](https://requests.readthedocs.io/) | HTTP requests |
| [Psutil](https://psutil.readthedocs.io/) | System and network information |
| [Aenum](https://aenum.readthedocs.io/en/latest/) | Advanced Enum classes and methods |
| `os` | Operating system interfaces and environment variables |
| `sys` | Python runtime and interpreter information |
| `shutil` | High-level file and directory operations |
| `socket` | Network connections and socket information |
| `webbrowser` | Opening web pages and search engines |
| `urllib.parse` | URL parsing and encoding |
| `subprocess` | Running external system commands |
| `platform` | Operating system and hardware information |
| `time` | Time-related operations and measurements |
| `pathlib` | Object-oriented filesystem paths |
| `secrets` | Cryptographically secure random generation |
| `string` | String constants and character sets |
| `textwrap` | Text wrapping and formatting |
| `collections.abc` | Abstract collection types and iterable interfaces |
| `typing` | Type hints and generic type definitions |
| `logging`| Logging functionality, including log levels, handlers, formatters and exception tracking |

### Optional dependencies

The `fun` extra provides:

- Pokémon
- Cowsay
- PyJokes


### Requirements

- Python 3.12 or newer.

