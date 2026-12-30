
Color Tutorial
==============

Welcome to the PyIOKitX Color tutorial!

The ``Color`` class provides a convenient way to create, manage and
convert colours in Python applications.

It is built on top of Rich's colour system and supports several
different colour representations, allowing you to work with colours
without manually handling conversions.

Throughout this tutorial, you will learn how to:

* Create colour objects.
* Understand supported colour formats.
* Convert between RGB, hexadecimal and ANSI formats.
* Generate ANSI escape sequences.
* Work with Rich colour representations.
* Compare colour objects.
* Explore standard ANSI colour names.
* Access colour reference documentation.
* Integrate colours into Printer applications.



Installation and Setup
----------------------

Install PyIOKitX:

.. code-block:: bash

   pip install pyiokitx

Import the ``Color`` class:

.. code-block:: python

   from pyiokit import Color

You can now create colour objects.


1. Creating Colour Objects
---------------------------

The ``Color`` class accepts several different input formats.

These include:

* ANSI colour names.
* 8-bit ANSI colour codes.
* Hexadecimal colour strings.
* RGB tuples.
* Rich colour strings.

ANSI Colour Names
~~~~~~~~~~~~~~~~~

The simplest way to create a colour is by using its standard ANSI
name.

.. code-block:: python

   red = Color("red")
   blue = Color("blue")
   green = Color("green")
   yellow = Color("yellow")
   cyan = Color("cyan")

Colour names are case-insensitive and surrounding whitespace is
ignored.

.. code-block:: python

   colour = Color("  RED  ")

8-bit ANSI Colour Codes
~~~~~~~~~~~~~~~~~~~~~~~

You can provide an integer between ``0`` and ``255`` to select a
colour from the 256-colour ANSI palette.

.. code-block:: python

   purple = Color(129)
   orange = Color(208)
   pink = Color(213)
   grey = Color(245)

These codes represent colours from the extended ANSI palette.

Hexadecimal Colours
~~~~~~~~~~~~~~~~~~~

Hexadecimal strings allow you to specify colours using RGB
hexadecimal notation.

.. code-block:: python

   purple = Color("#9B5DE5")
   blue = Color("#00BBF9")
   orange = Color("#FFA500")

Hexadecimal colours are particularly useful when matching a
specific application theme or design.

RGB Colours
~~~~~~~~~~~

You can also provide RGB values as a tuple containing three integers.

.. code-block:: python

   red = Color((255, 0, 0))
   green = Color((0, 255, 0))
   blue = Color((0, 0, 255))

Each component represents red, green or blue and must be between
``0`` and ``255``.

For example:

.. code-block:: python

   custom = Color((138, 43, 226))

Rich Colour Strings
~~~~~~~~~~~~~~~~~~~

The class also accepts Rich colour strings.

.. code-block:: python

   colour = Color("color(196)")

This allows you to use Rich's colour representation directly.


2. Understanding Colour Formats
--------------------------------

Different colour formats represent the same underlying colour
in different ways.

RGB
~~~

RGB stands for Red, Green and Blue.

Each component has a value between ``0`` and ``255``.

For example:

.. code-block:: python

   colour = Color((255, 165, 0))

This represents orange.

Hexadecimal
~~~~~~~~~~~

Hexadecimal colours use six hexadecimal digits to represent
red, green and blue components.

For example:

.. code-block:: python

   colour = Color("#FFA500")

The first two digits represent red, the next two represent green,
and the final two represent blue.

ANSI
~~~~

ANSI colour codes are used by terminals to display coloured text.

The extended 8-bit ANSI palette supports values from ``0`` to
``255``.

For example:

.. code-block:: python

   colour = Color(208)

Rich
~~~~

Rich provides its own colour representation, supporting colour
names, palette values and other formats.

PyIOKitX uses Rich internally to parse and manage colours.


3. Accessing Colour Properties
-------------------------------

Every ``Color`` object stores its RGB representation.

RGB Property
~~~~~~~~~~~~

Use ``rgb`` to access the stored RGB tuple.

.. code-block:: python

   colour = Color("#9B5DE5")

   print(colour.rgb)

Output:

.. code-block:: text

   (155, 93, 229)

ANSI Code Property
~~~~~~~~~~~~~~~~~~

The ``ansi_code`` property provides the original ANSI code when
one is available.

.. code-block:: python

   colour = Color(129)

   print(colour.ansi_code)

For colours created using formats without an original ANSI code,
this property may be ``None``.

Use ``to_ansi_code()`` if you need an ANSI code regardless of
the original input format.


4. Converting Colours
----------------------

The ``Color`` class includes several methods for converting
between colour representations.

Hexadecimal Conversion
~~~~~~~~~~~~~~~~~~~~~

Use ``to_hex()`` to obtain the hexadecimal representation.

.. code-block:: python

   colour = Color((155, 93, 229))

   print(colour.to_hex())

Output:

.. code-block:: text

   #9b5de5

The returned hexadecimal string uses lowercase letters.

RGB Conversion
~~~~~~~~~~~~~~

Use ``to_rgb()`` to obtain the RGB tuple.

.. code-block:: python

   colour = Color("#9B5DE5")

   print(colour.to_rgb())

Output:

.. code-block:: text

   (155, 93, 229)

RGB String Conversion
~~~~~~~~~~~~~~~~~~~~

Use ``to_rgb_str()`` to obtain an RGB string.

.. code-block:: python

   colour = Color("#9B5DE5")

   print(colour.to_rgb_str())

Output:

.. code-block:: text

   rgb(155,93,229)

ANSI Code Conversion
~~~~~~~~~~~~~~~~~~~~

Use ``to_ansi_code()`` to obtain an 8-bit ANSI colour code.

.. code-block:: python

   colour = Color("#9B5DE5")

   print(colour.to_ansi_code())

The method returns an integer between ``0`` and ``255``.

For colours that do not have an original ANSI code, Rich's
colour downgrade system selects an approximate palette colour.

ANSI Name Conversion
~~~~~~~~~~~~~~~~~~~~

Use ``to_ansi_name()`` to obtain the closest standard ANSI
colour name.

.. code-block:: python

   colour = Color("#9B5DE5")

   print(colour.to_ansi_name())

For custom colours, the returned name is an approximation based
on the nearest available ANSI palette colour.

ANSI String Conversion
~~~~~~~~~~~~~~~~~~~~~~

Use ``to_ansi_str()`` to obtain a Rich-compatible ANSI colour
string.

.. code-block:: python

   colour = Color(196)

   print(colour.to_ansi_str())

Output:

.. code-block:: text

   color(196)

Rich Conversion
~~~~~~~~~~~~~~~

Use ``to_rich()`` to obtain the Rich representation of the colour.

.. code-block:: python

   colour = Color("#9B5DE5")

   print(colour.to_rich())

This is useful when working with other Rich components.

Conversion Example
~~~~~~~~~~~~~~~~~~

The following example demonstrates several conversions:

.. code-block:: python

   colour = Color("#9B5DE5")

   print("Hex:", colour.to_hex())
   print("RGB:", colour.to_rgb())
   print("RGB string:", colour.to_rgb_str())
   print("ANSI code:", colour.to_ansi_code())
   print("ANSI name:", colour.to_ansi_name())
   print("ANSI string:", colour.to_ansi_str())
   print("Rich:", colour.to_rich())


5. ANSI Escape Sequences
-------------------------

ANSI escape sequences allow you to apply colours directly to
terminal output.

The ``to_ansi_escape()`` method generates a 24-bit ANSI escape
sequence using the colour's RGB values.

Foreground Colours
~~~~~~~~~~~~~~~~~~

By default, ``to_ansi_escape()`` generates a foreground colour
sequence.

.. code-block:: python

   colour = Color("#9B5DE5")

   print(
       colour.to_ansi_escape()
       + "Purple text"
       + "\033[0m"
   )

The ``\033[0m`` sequence resets terminal formatting.

Background Colours
~~~~~~~~~~~~~~~~~~

Set ``background=True`` to generate a background colour sequence.

.. code-block:: python

   colour = Color("#9B5DE5")

   print(
       colour.to_ansi_escape(background=True)
       + "Purple background"
       + "\033[0m"
   )

Understanding the Sequences
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The method uses:

* ``38`` for foreground colours.
* ``48`` for background colours.
* ``2`` to indicate 24-bit RGB colour.
* Three values for red, green and blue.

For example, a foreground sequence has the structure:

.. code-block:: text

   \033[38;2;R;G;Bm

A background sequence has the structure:

.. code-block:: text

   \033[48;2;R;G;Bm

These sequences are supported by terminals that support 24-bit
truecolour.


6. Comparing Colours
---------------------

The ``Color`` class supports equality comparisons.

Two ``Color`` objects are considered equal when their RGB values
are identical.

Basic Comparison
~~~~~~~~~~~~~~~~

.. code-block:: python

   first = Color("#FF0000")
   second = Color((255, 0, 0))

   print(first == second)

Output:

.. code-block:: text

   True

Different Colours
~~~~~~~~~~~~~~~~~

.. code-block:: python

   first = Color("red")
   second = Color("blue")

   print(first == second)

Output:

.. code-block:: text

   False

Colour comparisons use the underlying RGB values rather than
the original input format.

This means different representations of the same RGB colour
can compare as equal.


7. Listing ANSI Colour Names
-----------------------------

The ``list_ansi_names()`` method returns a list of standard
ANSI colour names.

.. code-block:: python

   names = Color.list_ansi_names()

   for name in names:
       print(name)

The returned names are sorted by their associated 8-bit ANSI
colour codes.

This is useful when exploring available terminal colours or
building colour selection tools.

Example: Displaying All Names
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   names = Color.list_ansi_names()

   print(f"Available colours: {len(names)}")

   for index, name in enumerate(names, start=1):
       print(f"{index}. {name}")


8. Colour Reference Links
--------------------------

The ``Color`` class includes a ``wiki()`` method for accessing
reference documentation about different colour formats.

Displaying All References
~~~~~~~~~~~~~~~~~~~~~~~~~

Calling ``wiki()`` without an argument returns a dictionary
containing all available reference links.

.. code-block:: python

   links = Color.wiki()

   for topic, url in links.items():
       print(f"{topic}: {url}")

Individual References
~~~~~~~~~~~~~~~~~~~~~

You can request a specific reference by supplying a topic.

Supported topics are:

* ``ansi``
* ``rgb``
* ``hex``
* ``rich``

.. code-block:: python

   print(Color.wiki("ansi"))
   print(Color.wiki("rgb"))
   print(Color.wiki("hex"))
   print(Color.wiki("rich"))

Topic names are case-insensitive and surrounding whitespace
is ignored.

Invalid Topics
~~~~~~~~~~~~~~

If an unsupported topic is provided, ``wiki()`` raises a
``ValueError``.

.. code-block:: python

   try:
       Color.wiki("unknown")
   except ValueError as error:
       print(error)


9. String Representations
--------------------------

The ``Color`` class provides string representations for displaying
and inspecting colour objects.

String Conversion
~~~~~~~~~~~~~~~~~

Calling ``str()`` on a colour returns its Rich colour representation.

.. code-block:: python

   colour = Color("#9B5DE5")

   print(str(colour))

Representation
~~~~~~~~~~~~~~

Calling ``repr()`` provides a more detailed representation.

.. code-block:: python

   colour = Color("#9B5DE5")

   print(repr(colour))

The representation includes RGB, hexadecimal and ANSI information.

These representations are particularly useful when debugging
applications.


10. Error Handling and Validation
----------------------------------

The ``Color`` class validates input when creating colour objects.

Invalid Types
~~~~~~~~~~~~~

Providing an unsupported input type raises ``TypeError``.

.. code-block:: python

   try:
       colour = Color([255, 0, 0])
   except TypeError as error:
       print(error)

Invalid Values
~~~~~~~~~~~~~~

Invalid colour values raise ``ValueError``.

For example:

.. code-block:: python

   try:
       colour = Color("#NOTACOLOR")
   except ValueError as error:
       print(error)

Invalid RGB Values
~~~~~~~~~~~~~~~~~~

RGB tuples must contain exactly three integers, each between
``0`` and ``255``.

.. code-block:: python

   try:
       colour = Color((300, 0, 0))
   except ValueError as error:
       print(error)

Valid RGB example:

.. code-block:: python

   colour = Color((255, 128, 64))

Validation Summary
~~~~~~~~~~~~~~~~~~

+----------------------+--------------------------------------+
| Input                | Requirement                          |
+======================+======================================+
| ANSI name            | Valid supported colour name          |
+----------------------+--------------------------------------+
| ANSI integer         | Integer from 0 to 255                |
+----------------------+--------------------------------------+
| Hexadecimal          | Valid hexadecimal colour string      |
+----------------------+--------------------------------------+
| RGB tuple            | Three integers from 0 to 255         |
+----------------------+--------------------------------------+
| Rich string          | Valid Rich colour representation     |
+----------------------+--------------------------------------+


11. Using Color with Printer
-----------------------------

The ``Color`` class is designed to work alongside the ``Printer``
class.

You can pass ``Color`` objects directly into Printer methods
to style terminal output.

.. code-block:: python

   from pyiokit import Printer, Color

   printer = Printer()

   PRIMARY = Color("#9B5DE5")
   SECONDARY = Color("#00BBF9")

   printer.printl(
       "Welcome to PyIOKitX!",
       styles=(PRIMARY, "bold")
   )

   printer.printl(
       "Application running.",
       styles=SECONDARY
   )

Creating an Application Theme
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For larger applications, define reusable colour objects.

.. code-block:: python

   from pyiokit import Printer, Color

   printer = Printer()

   PRIMARY = Color("#9B5DE5")
   SECONDARY = Color("#00BBF9")
   SUCCESS = Color("green")
   WARNING = Color("yellow")
   ERROR = Color("red")

   printer.banner(
       "APPLICATION",
       styles=(Color("white"), "bold"),
       background=PRIMARY
   )

   printer.printl(
       "Welcome!",
       styles=(SECONDARY, "bold")
   )

   printer.printl(
       "Everything is working.",
       styles=(SUCCESS, "bold")
   )

   printer.printl(
       "Check your settings.",
       styles=(WARNING, "bold")
   )

   printer.printl(
       "An error occurred.",
       styles=(ERROR, "bold")
   )


12. Complete Example
---------------------

The following example demonstrates several features of the
``Color`` class in one application.

.. code-block:: python

   from pyiokit import Printer, Color

   printer = Printer()

   PRIMARY = Color("#9B5DE5")
   SECONDARY = Color("#00BBF9")

   printer.banner(
       "COLOUR EXPLORER",
       styles=(Color("white"), "bold"),
       background=PRIMARY
   )

   colour = Color("#00BBF9")

   printer.printl(
       "Selected Colour",
       styles=(colour, "bold"),
       justify="center"
   )

   printer.divider("COLOUR INFORMATION")

   printer.table(
       [
           ["Hexadecimal", colour.to_hex()],
           ["RGB", str(colour.to_rgb())],
           ["RGB String", colour.to_rgb_str()],
           ["ANSI Code", str(colour.to_ansi_code())],
           ["ANSI Name", colour.to_ansi_name()],
           ["Rich", colour.to_rich()]
       ],
       headers=["Format", "Value"],
       title="Colour Conversions"
   )

   printer.divider("COMPARISON")

   another = Color((0, 187, 249))

   if colour == another:
       printer.status.success("The colours are identical.")
   else:
       printer.status.warning("The colours are different.")

   printer.pause()


13. Practice Challenges
------------------------

Try completing these challenges to develop your understanding
of the ``Color`` class.

Beginner
~~~~~~~~

1. Create five different colours using ANSI colour names.
2. Create a colour using a hexadecimal value.
3. Create a colour using an RGB tuple.
4. Print the RGB representation of a colour.
5. Display the hexadecimal representation of a colour.

Intermediate
~~~~~~~~~~~~

1. Convert one colour into every supported output format.
2. List all standard ANSI colour names.
3. Compare two colours created using different input formats.
4. Generate foreground and background ANSI escape sequences.
5. Display all available colour reference links.

Advanced
~~~~~~~~

1. Create a reusable colour theme for a terminal application.
2. Build an interactive colour selector using ``Printer.select()``.
3. Create a program that compares RGB colours.
4. Build a colour information table using ``Printer.table()``.
5. Create a terminal application that converts between colour formats.


Conclusion
----------

You have now explored the main features of the PyIOKitX
``Color`` class.

You should understand how to:

* Create colours using different input formats.
* Access stored RGB and ANSI information.
* Convert between colour representations.
* Generate 24-bit ANSI escape sequences.
* Compare colour objects.
* List standard ANSI colour names.
* Access colour reference documentation.
* Integrate colours into Printer applications.

The ``Color`` class makes colour management simpler and helps
you maintain consistent styling throughout your Python projects.


Next Steps
----------

Continue exploring the other PyIOKitX components:

* :doc:`Printer tutorial <printer>` - Learn how to create colourful
  and interactive terminal applications.
* :doc:`ASCII guide <ascii>` - ASCII implementations in PyIOKitX.
* :doc:`Logger guide <logger>` - A guide to logging with PyIOKitX.
* :doc:`Usage guide <usage>` - Explore the general usage of PyIOKitX.
* :doc:`Fun reference <fun>` - Explore the optional Fun dependency
* :doc:`Utils reference <utils>` - Explore the general-purpose utilities in PyIOKitX
* :doc:`System reference <system>` - Explore the system class, a binding of os, sys, shutil, and platform.
* :doc:`API reference <api>` - Explore the available classes and methods.

