# PyIOKitX

**A Python toolkit for building colourful, interactive and feature-rich CLI applications.**

PyIOKitX brings together powerful Python libraries into one convenient interface, making it easier to create polished command-line applications without repeatedly writing boilerplate code.

Designed for developers who want to build better terminal experiences, PyIOKitX combines terminal styling, interactive prompts, data tables, logging, system utilities and entertainment features in one toolkit.

## Features

- **Printer** – A versatile terminal printing and interaction system powered by [Rich](https://github.com/Textualize/rich).
- **Colours** – Simplified colour management, conversion and terminal styling.
- **Interactive Prompts** – Text input, confirmations, selection menus and multi-selection menus.
- **Data Tables** – Display Python collections, NumPy arrays and Pandas DataFrames directly in the terminal.
- **ASCII Art** – Generate decorative terminal text and artwork.
- **Logger** – Configurable logging with custom levels, formatters and file handlers.
- **System Utilities** – Access operating system information, environment variables, filesystem operations and more.
- **Network Utilities** – Tools for network-related operations.
- **Fun** – Optional entertainment features, including jokes, Pokémon, Cowsay and randomisation utilities.

## Installation

Install the core package using pip:

```bash
pip install pyiokitx
```

Alternatively, using uv:

```bash
uv add pyiokitx
```

### Optional features

Some functionality requires additional dependencies.

Install the entertainment features:

```bash
pip install "pyiokitx[fun]"
```

Or with uv:

```bash
uv add "pyiokitx[fun]"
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

## Modules

### Printer

The `Printer` class provides a central interface for terminal output and interaction.

It combines Rich's terminal rendering capabilities with convenient methods for creating polished CLI applications.

#### Printing

```python
printer.printl(
    "Hello, World!",
    styles=(Color("green"), "bold")
)
```

#### Banners

```python
printer.banner("PyIOKitX")
```

#### Dividers

```python
printer.divider("Section Title")
```

#### Typewriter Effect

```python
printer.typewriter(
    "Loading application...",
    delay=0.05
)
```

#### Status Messages

```python
printer.status.success("Operation completed")
printer.status.error("Something went wrong")
printer.status.warning("Check your configuration")
printer.status.info("Application information")
printer.status.debug("Debug information")
printer.status.critical("Critical error")
```

#### User Input

```python
name = printer.ask("Enter your name:")

password = printer.ask(
    "Enter your password:",
    password=True
)

confirmed = printer.confirm("Continue?")
```

#### Selection Menus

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

#### Path Selection

```python
path = printer.path("Select a file:")

directory = printer.path(
    "Select a directory:",
    only_directories=True
)
```

### Colours

The `Color` class simplifies terminal colour management and conversion.

It supports:

- ANSI colour names.
- 8-bit ANSI colour codes.
- Hexadecimal colours.
- RGB colour values.
- Rich-compatible colour representations.
- Conversion between supported colour formats.

Example:

```python
from pyiokit import Color

colour = Color("#8A2BE2")

print(colour.to_hex())
print(colour.to_rgb())
print(colour.to_ansi_code())
print(colour.to_rich())
```

Use colours with the `Printer` class:

```python
printer.printl(
    "Custom coloured text",
    styles=(Color("#8A2BE2"), "bold")
)
```

### Data Tables

PyIOKitX supports displaying different Python data structures using Rich tables.

Supported formats include:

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

### ASCII Art

The ASCII module provides tools for generating decorative terminal text and artwork.

It uses libraries such as PyFiglet and Art to create terminal-friendly designs.

### Logger

The `Logger` module wraps Python's built-in `logging` library, simplifying logging configuration while providing additional functionality for CLI applications.

#### Features

- **Custom Logging Levels** – Register additional levels, such as `TRACE`, `VERBOSE` and `NOTICE`, or create your own.
- **Custom Formatting** – Configure timestamps, log levels, process information, thread information and more.
- **Console Logging** – Display log messages directly in the terminal.
- **File Logging** – Save log messages to files.
- **Rotating File Logging** – Rotate log files based on size or time.
- **Exception Logging** – Record exceptions alongside their tracebacks.
- **Multiple Handlers** – Send messages to different destinations with different logging levels.

#### Usage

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

### System

The `System` module provides convenient access to Python runtime information and operating system functionality.

Its functionality includes:

- Python interpreter information.
- Environment variable management.
- Directory and filesystem operations.
- CPU and process information.
- File permissions and metadata.
- Path manipulation.
- File descriptor operations.
- Operating system information.

### Network

The `Network` module provides network-related utilities for CLI applications.

Refer to the documentation for the available methods and their requirements.

### Fun

The optional `Fun` module provides entertainment utilities and randomisation tools.

Install its additional dependencies:

```bash
pip install "pyiokitx[fun]"
```

#### PyJokes

Generate random programming jokes:

```python
from pyiokit import Fun, Category

fun = Fun()

print(fun.rand_joke())
print(fun.rand_joke(category=Category.CHUCK))
```

Retrieve all jokes:

```python
print(fun.all_jokes())
```

Or iterate over jokes individually:

```python
for joke in fun.jokenator():
    print(joke)
```

#### Cowsay

Generate ASCII speech bubbles:

```python
fun.cowzy("Hello from PyIOKitX!")

fun.random_cow("A random character!")
```

Retrieve available characters:

```python
print(fun.characters())
```

#### Pokémon

Retrieve Pokémon avatars and randomly selected Pokémon information:

```python
print(fun.pokemon_avatar("pikachu"))

pokemon = fun.pokemon_random()
print(pokemon)
```

#### Random Utilities

```python
print(fun.coin_flip())
print(fun.roll_dice())
print(fun.random_item(["Python", "JavaScript", "Rust"]))

numbers = fun.shuffle([1, 2, 3, 4, 5])
print(numbers)
```

#### Text Transformations

```python
print(fun.mock("Hello World"))
print(fun.clapify("PyIOKitX is awesome"))
print(fun.reverse("Python"))
print(fun.repeat_text("Hello! ", 3))
```

#### Other Features

```python
print(fun.fortune())

print(fun.magic_8_ball("Will I learn Python?"))

password = fun.password_generator(16)
print(password)
```

The password generator uses Python's `secrets` module for secure random selection.

The module also includes browser utilities:

```python
fun.xkcd()
fun.secret()
```

#### Printer Integration

The `Fun` class can optionally use PyIOKitX's `Printer`:

```python
from pyiokit import Fun, Printer

printer = Printer()
fun = Fun(printer=printer)

fun.fortune()
fun.rand_joke()
fun.cowzy("Welcome!")
```

Generated text is displayed through the supplied printer while still being returned by the relevant methods.

## Dependencies

PyIOKitX uses several third-party libraries and Python standard-library modules.

| Package / Module | Purpose |
|---|---|
| [Rich](https://github.com/Textualize/rich) | Terminal formatting and rendering |
| [Questionary](https://github.com/tmbo/questionary) | Interactive terminal prompts |
| [NumPy](https://numpy.org/) | Numerical data handling |
| [Pandas](https://pandas.pydata.org/) | Data manipulation |
| [PyFiglet](https://github.com/pwaller/pyfiglet) | ASCII text generation |
| [Art](https://github.com/sepandhaghighi/art) | ASCII artwork |
| [Aenum](https://aenum.readthedocs.io/en/latest/) | Advanced Enum functionality |

### Optional dependencies

The `fun` extra provides the additional packages required for its entertainment integrations, including:

- PyJokes
- Cowsay
- Pokémon-related functionality

### Standard Library

PyIOKitX also uses Python's standard library, including:

- `os` – Operating system interfaces and environment variables.
- `sys` – Python runtime and interpreter information.
- `shutil` – High-level filesystem operations.
- `socket` – Network connections and socket information.
- `webbrowser` – Opening web pages.
- `urllib.parse` – URL parsing and encoding.
- `subprocess` – Running external system commands.
- `platform` – Operating system and hardware information.
- `time` – Time-related operations.
- `pathlib` – Object-oriented filesystem paths.
- `secrets` – Cryptographically secure random generation.
- `string` – String constants and character sets.
- `textwrap` – Text wrapping and formatting.
- `collections.abc` – Abstract collection interfaces.
- `typing` – Type hints and generic type definitions.
- `logging` – Logging functionality.

## Requirements

- Python 3.12 or newer.

## Documentation

Full documentation, tutorials and API references are available on Read the Docs:

**[PyIOKitX Documentation](https://pyiokitx.readthedocs.io/en/latest/)**

## Links

- [PyPI](https://pypi.org/project/pyiokitx/)
- [Documentation](https://pyiokitx.readthedocs.io/en/latest/)

## Contributing

Contributions, suggestions and bug reports are welcome.

If you find an issue or have an idea for improving PyIOKitX, consider opening an issue or contributing to the project.

## License

See the repository for licensing information.