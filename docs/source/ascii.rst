
Ascii Tutorial
==============

The ``Ascii`` class provides tools for displaying ASCII art and decorative
terminal elements. It uses ``pyfiglet`` to generate large text designs and
``art`` to display pre-made ASCII illustrations.

It is useful for creating terminal banners, headings and visual elements
in command-line applications.

Features
--------

* Generate large ASCII text using different fonts.
* Display pre-made ASCII illustrations.
* Print decorative horizontal lines.
* Search and retrieve available ASCII fonts.
* Apply colours and text styling.
* Use built-in font presets.

Getting Started
---------------

Import the ``Ascii`` class:

.. code-block:: python

   from pyiokit import Ascii

Create an instance:

.. code-block:: python

   ascii_art = Ascii()

Displaying ASCII Text
---------------------

The ``print_ascii()`` method generates and displays large ASCII text.

It supports different fonts and built-in presets.

Built-in Presets
~~~~~~~~~~~~~~~~

PyIOKitX provides several predefined styles:

+----------+---------------+
| Preset   | Font          |
+==========+===============+
| default  | slant         |
+----------+---------------+
| block    | ansi_shadow   |
+----------+---------------+
| retro    | doom          |
+----------+---------------+
| clean    | small         |
+----------+---------------+
| cyber    | cybermedium   |
+----------+---------------+

You can also explore the available fonts using ``fonts()``.

Displaying ASCII Illustrations
------------------------------

The ``icon()`` method displays pre-made ASCII illustrations using the
``art`` library.

This is useful for adding decorative illustrations to terminal applications.

Decorative Lines
----------------

The ``line()`` method prints a horizontal line.

It can use a specified character and length, or use the terminal width
when no length is provided.

Finding Fonts
-------------

The ``fonts()`` method returns a sorted list of available ``pyfiglet``
fonts.

You can optionally provide a search string to filter the results.
The search is case-insensitive.

For example:

.. code-block:: python

   fonts = ascii_art.fonts("slant")

   for font in fonts:
       print(font)

API Reference
-------------

.. autoclass:: pyiokit.ascii.Ascii
   :members:
   :undoc-members:
   :show-inheritance:

Dependencies
------------

The ``Ascii`` module uses:

* `pyfiglet <https://pypi.org/project/pyfiglet/>`_
* `art <https://pypi.org/project/art/>`_

Install PyIOKitX with:

.. code-block:: bash

   pip install pyiokitx
