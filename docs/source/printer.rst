
Printer Tutorial
================

Welcome to the PyIOKitX Printer tutorial!

The ``Printer`` class is one of the main components of PyIOKitX. It provides
a collection of tools for building colourful, interactive and well-structured
command-line applications.

Throughout this tutorial, you will learn how to:

* Display styled terminal text.
* Understand and use the PyIOKitX colour system.
* Create banners and dividers.
* Add typewriter-style output.
* Collect user input.
* Build interactive menus.
* Display status messages.
* Present structured data using tables.
* Combine everything into a complete terminal application.



Installation and Setup
----------------------

Install PyIOKitX:

.. code-block:: bash

   pip install pyiokitx

Import the required classes:

.. code-block:: python

   from pyiokit import Printer, Color

Create your Printer instance:

.. code-block:: python

   printer = Printer()

You can now use the methods provided by the class.


Understanding the Colour System
-------------------------------

PyIOKitX includes a dedicated ``Color`` class for creating, managing
and converting terminal colours.

The ``Printer`` class uses ``Color`` objects to control foreground
colours, background colours and text styling.

Instead of manually writing ANSI escape codes or repeatedly converting
colour formats, you can create a ``Color`` object once and reuse it
throughout your application.

The ``Color`` class supports:

* Standard ANSI colour names.
* 8-bit ANSI colour codes.
* Hexadecimal colour values.
* RGB colour tuples.
* Rich colour strings.

For a complete tutorial covering every method and conversion, see
the :doc:`Color tutorial <colors>`.

Creating Colour Objects
~~~~~~~~~~~~~~~~~~~~~~~

Import ``Color`` from PyIOKitX:

.. code-block:: python

   from pyiokit import Printer, Color

   printer = Printer()

You can create a colour using several different formats.

**ANSI colour names**

.. code-block:: python

   red = Color("red")
   blue = Color("blue")
   green = Color("green")

**8-bit ANSI colour codes**

.. code-block:: python

   purple = Color(129)
   orange = Color(208)

These values represent colours from the 256-colour ANSI palette.

**Hexadecimal colours**

.. code-block:: python

   purple = Color("#9B5DE5")
   blue = Color("#00BBF9")

Hexadecimal values are useful when you want to use specific colours
from a design or application theme.

**RGB colours**

.. code-block:: python

   orange = Color((255, 165, 0))
   custom = Color((138, 43, 226))

RGB values use three integers representing red, green and blue.
Each component must be between 0 and 255.

**Rich colour strings**

.. code-block:: python

   custom = Color("color(196)")

Using Colours with Printer
~~~~~~~~~~~~~~~~~~~~~~~~~~

Once you have created a ``Color`` object, you can pass it directly
to Printer methods.

For example, use it as a foreground colour:

.. code-block:: python

   purple = Color("#9B5DE5")

   printer.printl(
       "This text is purple!",
       styles=purple
   )

You can also use it as a background colour:

.. code-block:: python

   printer.printl(
       "SYSTEM ONLINE",
       styles=Color("white"),
       bg=Color("green")
   )

Colour and Text Formatting
~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``styles`` parameter also accepts a tuple containing a ``Color``
object and a Rich formatting string.

This allows you to combine colours with formatting such as bold,
italic and underline.

.. code-block:: python

   printer.printl(
       "Important information",
       styles=(Color("yellow"), "bold")
   )

You can combine multiple formatting options:

.. code-block:: python

   printer.printl(
       "Formatted message",
       styles=(Color("cyan"), "bold italic underline")
   )

Reusing Colours
~~~~~~~~~~~~~~~

For larger applications, it is useful to define a consistent colour
scheme and reuse the same objects.

.. code-block:: python

   PRIMARY = Color("#9B5DE5")
   SECONDARY = Color("#00BBF9")
   SUCCESS = Color("green")
   ERROR = Color("red")

   printer.printl("Primary colour", styles=PRIMARY)
   printer.printl("Secondary colour", styles=SECONDARY)

   printer.printl(
       "Operation completed",
       styles=(SUCCESS, "bold")
   )

   printer.printl(
       "Operation failed",
       styles=(ERROR, "bold")
   )

Converting Colours
~~~~~~~~~~~~~~~~~~

A ``Color`` object stores its RGB representation and provides methods
for converting it into other colour formats.

For example:

.. code-block:: python

   purple = Color("#9B5DE5")

   print(purple.to_hex())
   print(purple.to_rgb())
   print(purple.to_rgb_str())
   print(purple.to_ansi_code())
   print(purple.to_ansi_name())
   print(purple.to_ansi_str())
   print(purple.to_rich())

These methods return different representations of the same colour.

You can also obtain a raw 24-bit ANSI escape sequence:

.. code-block:: python

   purple = Color("#9B5DE5")

   print(
       purple.to_ansi_escape()
       + "Purple text"
       + "\033[0m"
   )

The optional ``background=True`` argument generates a background
colour escape sequence instead.

.. code-block:: python

   print(
       purple.to_ansi_escape(background=True)
       + "Purple background"
       + "\033[0m"
   )

Finding Colour Information
~~~~~~~~~~~~~~~~~~~~~~~~~~

The ``Color`` class includes methods for exploring available colours
and accessing reference documentation.

To list standard ANSI colour names:

.. code-block:: python

   names = Color.list_ansi_names()

   for name in names:
       print(name)

To access colour reference links:

.. code-block:: python

   links = Color.wiki()

   print(links)

You can also request an individual reference:

.. code-block:: python

   print(Color.wiki("rgb"))
   print(Color.wiki("hex"))
   print(Color.wiki("ansi"))
   print(Color.wiki("rich"))

The ``Printer`` class provides ``print_codes()`` as a convenient way
to display these references in the terminal.

.. code-block:: python

   printer.print_codes()

Further Reading
~~~~~~~~~~~~~~~

This section covers the basics of using colours with Printer.

For a more detailed explanation of the ``Color`` class, continue to
the :doc:`Color tutorial <colors>`, which covers:

* Supported colour formats and validation.
* RGB, hexadecimal and ANSI conversions.
* Rich colour representations.
* ANSI escape sequences.
* Comparing colour objects.
* Listing standard ANSI colour names.
* Accessing colour reference links.



1. Printing Text
----------------

The ``printl()`` method is the main printing method in Printer.

It supports:

* Foreground colours.
* Background colours.
* Rich text formatting.
* Text alignment.
* Custom output widths.

Basic Printing
~~~~~~~~~~~~~~

Display a message by providing a string:

.. code-block:: python

   printer.printl("Hello, World!")
   printer.printl("Welcome to PyIOKitX!")

The default text colour is white.

Custom Colours
~~~~~~~~~~~~~~

Use the ``styles`` parameter to customise the foreground colour.

.. code-block:: python

   printer.printl(
       "Welcome!",
       styles=Color("cyan")
   )

You can also combine colours and formatting:

.. code-block:: python

   printer.printl(
       "Important message!",
       styles=(Color("yellow"), "bold")
   )

Alignment
~~~~~~~~~

The ``justify`` parameter controls text alignment.

Available values are:

* ``left``
* ``center``
* ``right``

.. code-block:: python

   printer.printl("Left aligned", justify="left")
   printer.printl("Centred text", justify="center")
   printer.printl("Right aligned", justify="right")

Width
~~~~~

The ``width`` parameter controls the width used for terminal output.

If no width is supplied, Printer uses the terminal width.

.. code-block:: python

   printer.printl(
       "This message uses a custom width.",
       width=40
   )

Background Colours
~~~~~~~~~~~~~~~~~~

Use ``bg`` to provide a background colour.

.. code-block:: python

   printer.printl(
       "WARNING",
       styles=(Color("white"), "bold"),
       bg=Color("red"),
       justify="center"
   )

Complete Example
~~~~~~~~~~~~~~~~

.. code-block:: python

   from pyiokit import Printer, Color

   printer = Printer()

   printer.printl("Normal message")

   printer.printl(
       "Important information",
       styles=(Color("yellow"), "bold")
   )

   printer.printl(
       "Application running",
       styles=(Color("white"), "bold"),
       bg=Color("green"),
       justify="center"
   )

2. Creating Banners
-------------------

The ``banner()`` method displays centred text inside a coloured background.

Banners are useful for application titles, welcome screens and section
headings.

Basic Banner
~~~~~~~~~~~~

.. code-block:: python

   printer.banner("PYIOKITX")

Custom Colours
~~~~~~~~~~~~~~

The ``styles`` parameter controls the foreground colour and formatting.

The ``background`` parameter controls the banner background.

.. code-block:: python

   printer.banner(
       "WELCOME",
       styles=(Color("white"), "bold"),
       background=Color("#9B5DE5")
   )

Padding
~~~~~~~

The ``pad`` parameter controls the space surrounding the banner text.

It accepts a tuple containing vertical and horizontal padding.

.. code-block:: python

   printer.banner(
       "MY APPLICATION",
       pad=(2, 4)
   )

The first value controls vertical padding, while the second controls
horizontal padding.

Complete Example
~~~~~~~~~~~~~~~~

.. code-block:: python

   printer.banner(
       "SYSTEM DASHBOARD",
       styles=(Color("white"), "bold"),
       background=Color("blue"),
       pad=(2, 4)
   )

3. Creating Dividers
--------------------

The ``divider()`` method displays a horizontal line across the terminal.

Basic Divider
~~~~~~~~~~~~~

.. code-block:: python

   printer.divider()

Adding a Title
~~~~~~~~~~~~~~

You can provide a title using the ``title`` parameter.

.. code-block:: python

   printer.divider("USER INFORMATION")

Custom Styling
~~~~~~~~~~~~~~

Use ``styles`` to customise the divider's appearance.

.. code-block:: python

   printer.divider(
       "SETTINGS",
       styles=(Color("purple"), "bold")
   )

Practical Example
~~~~~~~~~~~~~~~~~

.. code-block:: python

   printer.banner("USER PROFILE")

   printer.printl("Username: Alex")
   printer.printl("Account: Standard")

   printer.divider("SYSTEM INFORMATION")

   printer.printl("Operating System: Linux")
   printer.printl("Status: Online")

4. Typewriter Effect
--------------------

The ``typewriter()`` method prints text one character at a time.

This creates a typewriter-style animation that can be useful for
introductions, dialogue and terminal interfaces.

Basic Usage
~~~~~~~~~~~

.. code-block:: python

   printer.typewriter("Welcome to PyIOKitX!")

Controlling the Speed
~~~~~~~~~~~~~~~~~~~~~

The ``delay`` parameter controls the time between characters in seconds.

.. code-block:: python

   printer.typewriter(
       "This message appears slowly.",
       delay=0.1
   )

A smaller delay makes the text appear faster.

A larger delay makes the text appear slower.

Punctuation automatically receives twice the normal delay.

Custom Styling
~~~~~~~~~~~~~~

You can customise the text colour and formatting using ``styles``.

.. code-block:: python

   printer.typewriter(
       "Loading application...",
       delay=0.05,
       styles=(Color("cyan"), "bold")
   )

5. Asking for User Input
------------------------

The ``ask()`` method requests text input from the user.

It returns the entered value as a string.

Basic Input
~~~~~~~~~~~

.. code-block:: python

   name = printer.ask("What is your name?")

   printer.printl(f"Hello, {name}!")

Default Values
~~~~~~~~~~~~~~

Use ``default`` to provide a default response.

.. code-block:: python

   name = printer.ask(
       "Enter your name:",
       default="Guest"
   )

Password Input
~~~~~~~~~~~~~~

Set ``password=True`` to mask the characters entered by the user.

.. code-block:: python

   password = printer.ask(
       "Enter your password:",
       password=True
   )

Masking hides the input while it is being entered. It does not
automatically encrypt or securely store the returned string.

Custom Styling
~~~~~~~~~~~~~~

Use ``styles`` to customise the prompt.

.. code-block:: python

   name = printer.ask(
       "What is your name?",
       styles=(Color("green"), "bold")
   )

6. Confirmation Prompts
-----------------------

The ``confirm()`` method asks a yes-or-no question.

It returns a boolean value:

* ``True`` when the user confirms.
* ``False`` when the user declines.

Basic Confirmation
~~~~~~~~~~~~~~~~~~

.. code-block:: python

   confirmed = printer.confirm("Do you want to continue?")

   if confirmed:
       printer.printl("Continuing...")
   else:
       printer.printl("Operation cancelled.")

Default Responses
~~~~~~~~~~~~~~~~~

The ``default`` parameter determines the response when the user
submits without explicitly choosing an answer.

.. code-block:: python

   confirmed = printer.confirm(
       "Are you sure?",
       default=True
   )

Custom Styling
~~~~~~~~~~~~~~

.. code-block:: python

   printer.confirm(
       "Do you want to continue?",
       styles=(Color("yellow"), "bold")
   )

7. Text-Based Choice Prompts
----------------------------

The ``choose()`` method uses Rich's prompt system to request one choice
from a predefined list.

Unlike ``select()``, this method expects the user to enter or select
a textual choice rather than navigate an arrow-key menu.

Basic Usage
~~~~~~~~~~~

.. code-block:: python

   choice = printer.choose(
       "Choose an option:",
       ["Start", "Settings", "Exit"]
   )

   printer.printl(f"You selected: {choice}")

Default Choice
~~~~~~~~~~~~~~

Use ``default`` to provide an initial default choice.

.. code-block:: python

   choice = printer.choose(
       "Choose an option:",
       ["Start", "Settings", "Exit"],
       default="Start"
   )

Custom Styling
~~~~~~~~~~~~~~

.. code-block:: python

   choice = printer.choose(
       "Select a colour:",
       ["Red", "Green", "Blue"],
       styles=(Color("cyan"), "bold")
   )

8. Pausing Execution
--------------------

The ``pause()`` method pauses execution until the user presses Enter.

This is useful when users need time to read information before
continuing.

Basic Usage
~~~~~~~~~~~

.. code-block:: python

   printer.printl("Operation completed.")
   printer.pause()

Custom Message
~~~~~~~~~~~~~~

.. code-block:: python

   printer.pause("Press Enter to return to the menu...")

Custom Styling
~~~~~~~~~~~~~~

.. code-block:: python

   printer.pause(
       "Press Enter to continue...",
       styles=(Color("yellow"), "bold")
   )

9. Interactive Selection Menus
------------------------------

Printer includes interactive menus powered by the ``questionary`` library.

These methods allow users to navigate options using their keyboard.

Arrow-Key Selection
~~~~~~~~~~~~~~~~~~~

The ``select()`` method displays an interactive menu.

.. code-block:: python

   choice = printer.select(
       "What would you like to do?",
       [
           "View profile",
           "Change settings",
           "Exit"
       ]
   )

Users can navigate using the arrow keys and confirm with Enter.

Default Selection
~~~~~~~~~~~~~~~~~

You can specify an initially selected option using ``default``.

.. code-block:: python

   choice = printer.select(
       "Choose a section:",
       ["Home", "About", "Settings"],
       default="Home"
   )

Cancellation
~~~~~~~~~~~~

If the prompt is cancelled, ``select()`` returns an empty string.

.. code-block:: python

   choice = printer.select(
       "Choose an option:",
       ["Start", "Exit"]
   )

   if not choice:
       printer.printl("Selection cancelled.")

Multiple Selection
~~~~~~~~~~~~~~~~~~

The ``multi_select()`` method allows users to select several options.

.. code-block:: python

   selected = printer.multi_select(
       "Choose your favourite features:",
       [
           "Printing",
           "Colours",
           "Tables",
           "Menus"
       ]
   )

Users can move between options, press Space to toggle selections,
and press Enter to confirm.

The method returns a list of selected options.

.. code-block:: python

   for item in selected:
       printer.printl(f"- {item}")

If cancelled, it returns an empty list.

10. Selecting Filesystem Paths
------------------------------

The ``path()`` method provides an interactive filesystem path prompt.

It supports path completion using Tab.

Basic Usage
~~~~~~~~~~~

.. code-block:: python

   selected_path = printer.path("Choose a path:")

Directory Selection
~~~~~~~~~~~~~~~~~~~

Set ``only_directories=True`` to restrict the selection to directories.

.. code-block:: python

   directory = printer.path(
       "Choose a directory:",
       only_directories=True
   )

Cancellation
~~~~~~~~~~~~

If cancelled, the method returns an empty string.

.. code-block:: python

   directory = printer.path("Select a directory:")

   if directory:
       printer.printl(f"Selected: {directory}")
   else:
       printer.printl("No path selected.")

11. Status Messages
-------------------

Every Printer instance contains a ``status`` attribute.

It provides methods for displaying common status messages with
predefined colours and formatting.

Creating a Printer with Icons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

By default, status messages do not include icons.

You can enable them when creating the Printer instance:

.. code-block:: python

   printer = Printer(icons=True)

Success Messages
~~~~~~~~~~~~~~~~

Use ``success()`` for successful operations.

.. code-block:: python

   printer.status.success("File saved successfully!")

Error Messages
~~~~~~~~~~~~~~

Use ``error()`` when an operation fails.

.. code-block:: python

   printer.status.error("Unable to connect to the server.")

Warning Messages
~~~~~~~~~~~~~~~~

Use ``warning()`` to highlight something that requires attention.

.. code-block:: python

   printer.status.warning("This action cannot be undone.")

Information Messages
~~~~~~~~~~~~~~~~~~~~

Use ``info()`` to display general information.

.. code-block:: python

   printer.status.info("Application is running.")

Debug Messages
~~~~~~~~~~~~~~

Use ``debug()`` to display debugging information.

.. code-block:: python

   printer.status.debug("Loading configuration file.")

Critical Messages
~~~~~~~~~~~~~~~~~

Use ``critical()`` for particularly important errors.

.. code-block:: python

   printer.status.critical("Unable to continue!")

Combining Status Messages
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   printer.status.info("Starting application...")
   printer.status.success("Configuration loaded.")
   printer.status.warning("Optional dependency not found.")
   printer.status.error("Connection failed.")
   printer.status.debug("Retrying connection...")
   printer.status.critical("Unable to continue.")

12. Displaying Tables
---------------------

The ``table()`` method displays structured data using Rich tables.

It supports:

* Python lists and tuples.
* Dictionaries.
* Pandas DataFrames and Series.
* NumPy arrays.

Values are converted into strings before being displayed.

Basic Table
~~~~~~~~~~~

.. code-block:: python

   data = [
       ["Alex", 15, "Developer"],
       ["Sam", 16, "Designer"],
       ["Jamie", 15, "Engineer"]
   ]

   printer.table(
       data,
       headers=["Name", "Age", "Role"]
   )

The ``headers`` parameter defines the column names.

Adding a Title
~~~~~~~~~~~~~~

Use ``title`` to add a heading to your table.

.. code-block:: python

   printer.table(
       data,
       headers=["Name", "Age", "Role"],
       title="Team Members"
   )

Displaying Dictionaries
~~~~~~~~~~~~~~~~~~~~~~~

You can provide a list of dictionaries.

.. code-block:: python

   users = [
       {"Name": "Alex", "Role": "Developer"},
       {"Name": "Sam", "Role": "Designer"},
       {"Name": "Jamie", "Role": "Engineer"}
   ]

   printer.table(users)

If headers are not supplied, the keys from the first dictionary
are used as the column names.

Displaying Simple Lists
~~~~~~~~~~~~~~~~~~~~~~~

A simple list is automatically converted into a single-column table.

.. code-block:: python

   languages = ["Python", "JavaScript", "C++", "Rust"]

   printer.table(
       languages,
       title="Programming Languages"
   )

NumPy Arrays
~~~~~~~~~~~~

Printer supports one-dimensional and two-dimensional NumPy arrays.

.. code-block:: python

   import numpy as np

   numbers = np.array([
       [10, 20],
       [30, 40],
       [50, 60]
   ])

   printer.table(
       numbers,
       headers=["Column A", "Column B"],
       title="NumPy Data"
   )

Arrays with more than two dimensions raise a ``ValueError``.

Pandas DataFrames
~~~~~~~~~~~~~~~~~

You can display a Pandas DataFrame directly.

.. code-block:: python

   import pandas as pd

   data = pd.DataFrame({
       "Name": ["Alex", "Sam", "Jamie"],
       "Score": [85, 92, 78],
       "Passed": [True, True, True]
   })

   printer.table(
       data,
       title="Student Results"
   )

Pandas Series
~~~~~~~~~~~~~

Pandas Series are also supported.

.. code-block:: python

   scores = pd.Series(
       [85, 92, 78],
       name="Score"
   )

   printer.table(scores)

Displaying Indexes
~~~~~~~~~~~~~~~~~~

For Pandas DataFrames and Series, use ``show_index=True`` to include
their indexes as an additional column.

.. code-block:: python

   printer.table(
       data,
       show_index=True,
       title="Results with Index"
   )

Displaying Row Separators
~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``show_lines=True`` to display horizontal lines between rows.

.. code-block:: python

   printer.table(
       data,
       show_lines=True
   )

Custom Headers
~~~~~~~~~~~~~~

You can provide your own column names using ``headers``.

.. code-block:: python

   values = [
       [10, 20],
       [30, 40]
   ]

   printer.table(
       values,
       headers=["First Value", "Second Value"]
   )

Table Validation
~~~~~~~~~~~~~~~~

Each row must contain the same number of values as there are headers.

If a row has a different number of values, ``table()`` raises a
``ValueError``.

13. Colour Reference Links
--------------------------

The ``print_codes()`` method displays clickable links to colour
reference documentation.

.. code-block:: python

   printer.print_codes()

It provides references for:

* ANSI colour codes.
* RGB colours.
* Hexadecimal colours.
* Rich colour documentation.

The links use terminal hyperlink support, so they can be opened in
compatible terminal applications.

14. Building a Complete Application
-----------------------------------

Now combine the features you have learned to create a small interactive
terminal dashboard.

This example demonstrates how Printer can be used as the presentation
and interaction layer of a CLI application.

.. code-block:: python

   from pyiokit import Printer, Color

   printer = Printer(icons=True)

   PRIMARY = Color("#9B5DE5")
   SECONDARY = Color("#00BBF9")

   printer.banner(
       "PYIOKITX DASHBOARD",
       styles=(Color("white"), "bold"),
       background=PRIMARY
   )

   printer.typewriter(
       "Welcome to your terminal dashboard!",
       delay=0.03,
       styles=(SECONDARY, "bold")
   )

   name = printer.ask(
       "Enter your name:",
       default="Guest"
   )

   printer.status.success(f"Welcome, {name}!")

   printer.divider("MAIN MENU")

   while True:
       choice = printer.select(
           "What would you like to do?",
           [
               "View information",
               "View team members",
               "About PyIOKitX",
               "Exit"
           ]
       )

       if not choice:
           printer.status.warning("Menu cancelled.")
           break

       if choice == "View information":
           printer.status.info("You are using PyIOKitX.")

       elif choice == "View team members":
           members = [
               ["Alex", "Developer"],
               ["Sam", "Designer"],
               ["Jamie", "Engineer"]
           ]

           printer.table(
               members,
               headers=["Name", "Role"],
               title="Team Members",
               show_lines=True
           )

       elif choice == "About PyIOKitX":
           printer.printl(
               "PyIOKitX is a Python toolkit for CLI development.",
               styles=(SECONDARY, "bold")
           )

       elif choice == "Exit":
           if printer.confirm("Are you sure you want to exit?"):
               printer.status.success("Goodbye!")
               break

       printer.pause()

15. Practice Challenges
-----------------------

Try completing these challenges to develop your understanding
of the Printer class.

Beginner
~~~~~~~~

1. Create a welcome screen using ``banner()``.
2. Ask the user for their name using ``ask()``.
3. Display a personalised greeting using ``printl()``.
4. Use ``divider()`` to separate sections.
5. Display a success message using ``status.success()``.

Intermediate
~~~~~~~~~~~~

1. Create a menu using ``select()`` with at least four options.
2. Use ``multi_select()`` to let users select several programming languages.
3. Add a confirmation prompt before allowing the user to exit.
4. Use ``path()`` to let the user select a directory.
5. Display application information using ``table()``.

Advanced
~~~~~~~~

1. Build a terminal dashboard with multiple menu pages.
2. Create a file browser using ``path()`` and ``table()``.
3. Build a data viewer that accepts Pandas DataFrames.
4. Create an application introduction using ``typewriter()``.
5. Develop a consistent application theme using reusable ``Color`` objects.

Conclusion
----------

You have now explored the main features of the PyIOKitX ``Printer`` class.

You should understand how to:

* Display styled terminal text.
* Use the PyIOKitX colour system.
* Create banners and dividers.
* Produce typewriter-style output.
* Collect user input and confirmations.
* Build interactive selection menus.
* Display status messages.
* Present structured data using tables.
* Combine these features into a complete CLI application.


Next Steps
----------

Continue exploring the other PyIOKitX components:

* :doc:`Color reference <color>` - Explore how colors work in PyIOKitX.
* :doc:`ASCII guide <ascii>` - ASCII implementations in PyIOKitX.
* :doc:`Logger guide <logger>` - A guide to logging with PyIOKitX.
* :doc:`Usage guide <usage>` - Explore the general usage of PyIOKitX.
* :doc:`Fun reference <fun>` - Explore the optional Fun dependency
* :doc:`System reference <system>` - Explore the system class, a binding of os, sys, shutil, and platform.
* :doc:`Utils reference <utils>` - Explore the general-purpose utilities in PyIOKitX
* :doc:`API reference <api>` - Explore the available classes and methods.
