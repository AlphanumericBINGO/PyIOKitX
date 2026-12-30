
Fun Tutorial
==========

The ``Fun`` class provides entertainment features for command-line
applications. It brings together joke generation, ASCII cowsay messages,
and Pokémon-related functionality.

Some features use optional third-party dependencies, so you can install
only the functionality you want.

Features
--------

* Generate random jokes.
* Retrieve collections of jokes.
* Display ASCII characters and messages using ``cowsay``.
* Explore available cowsay characters.
* Retrieve Pokémon avatars.
* Generate random Pokémon.

Installation
------------

The entertainment features use optional dependencies.

To install all Fun dependencies, run:

.. code-block:: bash

   pip install "pyiokitx[fun]"

Or, using ``uv``:

.. code-block:: bash

   uv add "pyiokitx[fun]"

You can also install the dependencies individually:

.. code-block:: bash

   pip install pyjokes cowsay pokemon

Importing Fun
-------------

Import ``Fun`` and ``Category`` from PyIOKitX:

.. code-block:: python

   from pyiokit import Fun, Category

Create an instance:

.. code-block:: python

   fun = Fun()

Jokes
-----

The ``Fun`` class uses ``pyjokes`` to generate jokes.

Random jokes
~~~~~~~~~~~~

Use ``joke()`` to retrieve a joke:

.. code-block:: python

   joke = fun.joke()
   print(joke)

You can specify a category and language:

.. code-block:: python

   joke = fun.joke(
       category=Category.NEUTRAL,
       language="en"
   )

Available categories
^^^^^^^^^^^^^^^^^^^^

The ``Category`` enum provides three options:

+-----------+-------------------------------+
| Category  | Description                   |
+===========+===============================+
| ``ALL``   | All available joke categories.|
+-----------+-------------------------------+
| ``NEUTRAL`` | Neutral jokes.               |
+-----------+-------------------------------+
| ``CHUCK`` | Chuck Norris jokes.           |
+-----------+-------------------------------+

Retrieve all jokes
~~~~~~~~~~~~~~~~~~

Use ``all_jokes()`` to retrieve a collection of jokes:

.. code-block:: python

   jokes = fun.all_jokes()

   print(jokes)

Generate jokes continuously
~~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``jokenator()`` to iterate over generated jokes:

.. code-block:: python

   for joke in fun.jokenator():
       print(joke)

Cowsay
------

The ``Fun`` class integrates with ``cowsay`` to display messages
alongside ASCII characters.

Display a message
~~~~~~~~~~~~~~~~~

Use ``cowzy()`` to generate an ASCII message:

.. code-block:: python

   message = fun.cowzy("Welcome to PyIOKitX!")
   print(message)

Choose a character
^^^^^^^^^^^^^^^^^

You can specify which character should display the message:

.. code-block:: python

   message = fun.cowzy(
       "Hello!",
       character="tux"
   )

   print(message)

Available characters
~~~~~~~~~~~~~~~~~~~~

Use ``characters()`` to retrieve the available cowsay characters:

.. code-block:: python

   for character in fun.characters():
       print(character)

If you provide an unknown character to ``cowzy()``, a ``ValueError``
is raised.

Pokémon
-------

The ``Fun`` class also provides Pokémon-related functionality using
the optional ``pokemon`` dependency.

Retrieve a Pokémon avatar
~~~~~~~~~~~~~~~~~~~~~~~~

Use ``pokemon_avatar()`` to retrieve an avatar using a Pokémon
identifier:

.. code-block:: python

   avatar = fun.pokemon_avatar("pikachu")
   print(avatar)

Retrieve a random Pokémon
~~~~~~~~~~~~~~~~~~~~~~~~~

Use ``pokemon_random()`` to retrieve a randomly selected Pokémon:

.. code-block:: python

   pokemon = fun.pokemon_random()
   print(pokemon)

Optional Dependencies
---------------------

The ``Fun`` class imports its third-party dependencies when their
functionality is requested.

This means you can use other PyIOKitX modules without installing
``pyjokes``, ``cowsay`` or ``pokemon``.

If a required dependency is missing, the relevant method raises
an ``ImportError`` explaining how to install the optional dependencies.

API Reference
-------------

Category
~~~~~~~~

.. autoclass:: pyiokit.fun.Category
   :members:
   :undoc-members:

Fun
~~~

.. autoclass:: pyiokit.fun.Fun
   :members:
   :undoc-members:
   :show-inheritance:

Next Steps
----------

Continue exploring the other PyIOKitX components:

* :doc:`Printer tutorial <printer>` - Learn how to create colourful
  and interactive terminal applications.
* :doc:`ASCII guide <ascii>` - ASCII implementations in PyIOKitX.
* :doc:`Logger guide <logger>` - A guide to logging with PyIOKitX.
* :doc:`Usage guide <usage>` - Explore the general usage of PyIOKitX.
* :doc:`Color reference <color>` - Explore how colors work in PyIOKitX.
* :doc:`System reference <system>` - Explore the system class, a binding of os, sys, shutil, and platform.
* :doc:`API reference <api>` - Explore the available classes and methods.
