Getting Started
===============

Importing PyIOKitX
------------------

PyIOKitX is installed as ``pyiokitx`` but imported in Python as ``pyiokit``.

For example:

.. code-block:: python

   from pyiokit import Printer, Color, Ascii, Fun, Utils, System

Printing to the terminal
------------------------

Create a ``Printer`` instance to use its terminal-output features:

.. code-block:: python

   from pyiokit import Printer

   printer = Printer()
   printer.printl("Hello from PyIOKitX!")

For more detailed information, see the :doc:`Printer Documentation <printer>`

Working with colours
--------------------

The ``Color`` class accepts supported colour representations. For example:

.. code-block:: python

   from pyiokit import Color

   colour = Color("#8B5CF6")
   print(colour.to_hex())

ASCII artwork
-------------

The ``Ascii`` class provides ASCII-art utilities:

.. code-block:: python

   from pyiokit import Ascii

   ascii_art = Ascii()
   ascii_art.print_ascii("PyIOKitX")

To find out more about ASCII, visit the :doc:`ASCII guide <ascii>` 


System Settings
---------------

The ``System`` class provides access to system, os and global variables on your device.

.. code-block:: python
   
   from pyiokit import System

   home_dir = System.home() 

   print(home_dir)

To learn more about it, visit the :doc:`System guide <system>`

----------------------------------------------------------------------
More detail about the available classes and methods is provided in the
:doc:`api` reference.
