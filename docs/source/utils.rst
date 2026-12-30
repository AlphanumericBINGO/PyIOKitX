
Utils Tutorial
==============

Welcome to the PyIOKitX Utils tutorial!

The ``Utils`` class provides a collection of general-purpose utilities
designed to simplify common tasks when developing Python applications,
particularly command-line interfaces.

It includes tools for:

* Terminal management and environment detection.
* Formatting byte sizes and durations.
* Truncating and wrapping text.
* Generating cryptographically secure random strings.
* Constraining numerical values.
* Flattening nested collections.
* Removing duplicate elements while preserving order.

Getting Started
---------------

Import the ``Utils`` class:

.. code-block:: python

   from pyiokit import Utils

All methods in ``Utils`` are static, meaning you do not need to
create an instance of the class.

.. code-block:: python

   from pyiokit import Utils

   print(Utils.get_terminal_size())
   print(Utils.format_bytes(1024))
   print(Utils.random_string())

Terminal Utilities
------------------

The ``Utils`` class provides several methods for interacting with
the terminal and detecting its capabilities.

Clear Terminal
~~~~~~~~~~~~~~

Use ``clear()`` to clear the terminal screen.

.. code-block:: python

   Utils.clear()

The command used depends on the operating system:

* Windows uses ``cls``.
* Other operating systems use ``clear``.

.. note::

   This method executes a system command using ``os.system()``.
   Its behaviour depends on the availability of the relevant command
   in the environment.

Terminal Dimensions
~~~~~~~~~~~~~~~~~~~

Use ``get_terminal_size()`` to retrieve the current terminal dimensions.

.. code-block:: python

   width, height = Utils.get_terminal_size()

   print(f"Terminal width: {width}")
   print(f"Terminal height: {height}")

The method returns a tuple containing:

* Terminal width in characters.
* Terminal height in characters.

Terminal Detection
~~~~~~~~~~~~~~~~~~

Use ``is_terminal()`` to check whether standard output is connected
to an interactive terminal.

.. code-block:: python

   if Utils.is_terminal():
       print("Running inside a terminal.")
   else:
       print("Output is redirected or not attached to a terminal.")

This is useful when deciding whether to display interactive terminal
features or use simpler output.

Colour Support Detection
~~~~~~~~~~~~~~~~~~~~~~~~

Use ``supports_color()`` to check whether the current environment
is likely to support terminal colours.

.. code-block:: python

   if Utils.supports_color():
       print("Colour output is likely supported.")
   else:
       print("Colour output may not be supported.")

The method checks three conditions:

* Standard output must be connected to a terminal.
* The ``NO_COLOR`` environment variable must not be present.
* The ``TERM`` environment variable must not be set to ``dumb``.

.. note::

   This is an environment-based check, not a guarantee that every
   colour format or terminal styling feature will work.

Formatting Utilities
--------------------

The formatting methods help convert values into more readable
representations.

Format Bytes
~~~~~~~~~~~~

Use ``format_bytes()`` to convert a byte count into a human-readable
size.

.. code-block:: python

   print(Utils.format_bytes(1024))
   print(Utils.format_bytes(1048576))
   print(Utils.format_bytes(1073741824))

Example output:

.. code-block:: text

   1.00 KB
   1.00 MB
   1.00 GB

The method uses binary units, where each unit represents 1024
of the previous unit.

Supported units:

+------+----------------------------+
| Unit | Description                |
+======+============================+
| B    | Bytes                      |
+------+----------------------------+
| KB   | Kilobytes (1024 bytes)     |
+------+----------------------------+
| MB   | Megabytes                  |
+------+----------------------------+
| GB   | Gigabytes                  |
+------+----------------------------+
| TB   | Terabytes                  |
+------+----------------------------+
| PB   | Petabytes                  |
+------+----------------------------+

You can also specify the number of decimal places:

.. code-block:: python

   print(Utils.format_bytes(1536000, precision=3))

Example output:

.. code-block:: text

   1.465 MB

.. note::

   Negative byte counts raise ``ValueError``.

Format Duration
~~~~~~~~~~~~~~~

Use ``format_duration()`` to convert a duration in seconds into
a readable representation.

.. code-block:: python

   print(Utils.format_duration(45))
   print(Utils.format_duration(125))
   print(Utils.format_duration(3665))

Example output:

.. code-block:: text

   45s
   2m 5s
   1h 1m 5s

The output uses:

* ``h`` for hours.
* ``m`` for minutes.
* ``s`` for seconds.

Zero-valued units are omitted unless the duration is zero.

.. note::

   Fractional seconds are converted to integers before formatting.

Truncate Text
~~~~~~~~~~~~~

Use ``truncate()`` to shorten a string to a specified maximum length.

.. code-block:: python

   text = "Welcome to the PyIOKitX documentation!"

   print(Utils.truncate(text, 20))

Example output:

.. code-block:: text

   Welcome to the PyI...

You can customise the suffix:

.. code-block:: python

   print(
       Utils.truncate(
           "This is a long message",
           length=15,
           suffix="..."
       )
   )

The suffix is included within the maximum output length.

Wrap Text
~~~~~~~~~

Use ``wrap_text()`` to wrap long text across multiple lines.

.. code-block:: python

   text = (
       "PyIOKitX provides useful utilities "
       "for building command-line applications."
   )

   print(Utils.wrap_text(text, width=30))

The ``width`` argument determines the maximum line width.

.. note::

   ``wrap_text()`` uses Python's ``textwrap.fill()`` function.
   It wraps text at word boundaries where possible.

General Helpers
----------------

The ``Utils`` class also includes general-purpose methods for
working with strings, numbers and collections.

Random String
~~~~~~~~~~~~~

Use ``random_string()`` to generate a random string.

.. code-block:: python

   random_value = Utils.random_string()

   print(random_value)

The default length is 12 characters.

You can specify a different length:

.. code-block:: python

   print(Utils.random_string(length=24))

You can also provide a custom alphabet:

.. code-block:: python

   print(
       Utils.random_string(
           length=10,
           alphabet="ABCDEF0123456789"
       )
   )

The method uses Python's ``secrets`` module, making it suitable
for generating security-sensitive random strings.

.. warning::

   An empty alphabet or negative length raises ``ValueError``.
   An empty string is returned when the requested length is zero.

Clamp
~~~~~

Use ``clamp()`` to constrain a numerical value within an inclusive
range.

.. code-block:: python

   print(Utils.clamp(15, 0, 10))
   print(Utils.clamp(-5, 0, 10))
   print(Utils.clamp(5, 0, 10))

Example output:

.. code-block:: text

   10
   0
   5

The method accepts:

* The value to constrain.
* The minimum permitted value.
* The maximum permitted value.

If the value is already within the range, it remains unchanged.

.. note::

   If the minimum exceeds the maximum, ``ValueError`` is raised.

Flatten
~~~~~~~

Use ``flatten()`` to convert nested lists and tuples into a single
flat list.

.. code-block:: python

   nested = [
       1,
       [2, 3],
       [4, [5, 6]],
       (7, 8)
   ]

   result = Utils.flatten(nested)

   print(result)

Example output:

.. code-block:: text

   [1, 2, 3, 4, 5, 6, 7, 8]

The method recursively processes nested lists and tuples.

Other iterable types, such as sets and generators, are treated
as individual elements rather than recursively flattened.

Unique
~~~~~~

Use ``unique()`` to remove duplicate elements from an iterable
while preserving their original order.

.. code-block:: python

   numbers = [1, 2, 2, 3, 4, 4, 5]

   result = Utils.unique(numbers)

   print(result)

Example output:

.. code-block:: text

   [1, 2, 3, 4, 5]

It also works with other iterables:

.. code-block:: python

   names = ("Alice", "Bob", "Alice", "Charlie", "Bob")

   print(Utils.unique(names))

The method keeps the first occurrence of each element.

.. warning::

   Elements must be hashable. Attempting to process unhashable
   elements, such as lists or dictionaries, raises ``TypeError``.

Complete Example
----------------

The following example demonstrates several utilities together.

.. code-block:: python

   from pyiokit import Utils, Printer

   printer = Printer()

   printer.banner("PYIOKITX UTILITIES")

   printer.divider("Terminal")

   width, height = Utils.get_terminal_size()

   printer.printl(f"Width: {width}")
   printer.printl(f"Height: {height}")
   printer.printl(f"Colour support: {Utils.supports_color()}")

   printer.divider("Formatting")

   printer.printl(Utils.format_bytes(1048576))
   printer.printl(Utils.format_duration(3665))

   printer.divider("Text")

   printer.printl(
       Utils.truncate("Welcome to PyIOKitX!", 12)
   )

   printer.printl(
       Utils.wrap_text(
           "PyIOKitX makes building CLI applications easier.",
           width=30
       )
   )

   printer.divider("Randomisation")

   printer.printl(Utils.random_string(16))

   printer.divider("Collections")

   nested = [1, [2, 3], [4, [5, 6]]]

   printer.printl(str(Utils.flatten(nested)))
   printer.printl(str(Utils.unique([1, 2, 2, 3, 3, 4])))

API Reference
-------------

.. autoclass:: pyiokit.utils.Utils
   :members:
   :undoc-members:
   :show-inheritance:

Related Documentation
---------------------

* :doc:`Printer tutorial <printer>` - Learn how to create colourful
  and interactive terminal applications.
* :doc:`Color reference <color>` - Explore how colors work in PyIOKitX.
* :doc:`ASCII guide <ascii>` - ASCII implementations in PyIOKitX.
* :doc:`Logger guide <logger>` - A guide to logging with PyIOKitX.
* :doc:`Usage guide <usage>` - Explore the general usage of PyIOKitX.
* :doc:`Fun reference <fun>` - Explore the optional Fun dependency
* :doc:`System reference <system>` - Explore the system class, a binding of os, sys, shutil, and platform.

