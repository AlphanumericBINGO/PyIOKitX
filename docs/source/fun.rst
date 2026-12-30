
Fun Tutorial
============

Welcome to the PyIOKitX Fun tutorial!

The ``Fun`` class provides a collection of entertainment utilities and
randomisation tools for command-line applications.

It integrates several optional Python libraries and includes tools for:

* Generating random jokes using PyJokes.
* Creating ASCII speech bubbles using Cowsay.
* Displaying Pokémon avatars and information.
* Generating random fortunes and Magic 8 Ball responses.
* Transforming text.
* Opening random XKCD comics.
* Selecting and shuffling random items.
* Simulating dice rolls and coin flips.
* Generating secure random passwords.

Getting Started
---------------

Import the ``Fun`` class:

.. code-block:: python

   from pyiokit import Fun

   fun = Fun()

You can now access the available utilities through the ``fun`` instance.

Printer Integration
-------------------

The ``Fun`` class supports optional integration with PyIOKitX's
``Printer`` class.

When a printer is supplied, methods that generate text output
automatically display their results through it.

.. code-block:: python

   from pyiokit import Fun, Printer, Category

   printer = Printer()
   fun = Fun(printer=printer)

   fun.fortune()
   fun.rand_joke(category=Category.CHUCK)

The methods still return their generated content, allowing you to
store or process the results.

.. note::

   Not every method uses the printer. For example, ``jokenator()``
   yields jokes as an iterable, ``pokemon_random()`` returns a dictionary, and
   ``xkcd()`` and ``secret()`` open a web browser.

Optional Dependencies
---------------------

Some features require additional third-party packages.

Install the optional ``fun`` dependencies using:

.. code-block:: bash

   pip install "pyiokitx[fun]"

Alternatively, with ``uv``:

.. code-block:: bash

   uv add "pyiokitx[fun]"

.. note::

   The ``Fun`` class imports optional dependencies only when their
   functionality is requested. You can use its built-in randomisation
   and text utilities without installing the optional integrations.

PyJokes
-------

PyIOKitX integrates with the PyJokes library to provide random
programming-related jokes.

Random Joke
~~~~~~~~~~~

Use ``rand_joke()`` to retrieve a random joke.

.. code-block:: python

   fun.rand_joke()

You can specify a category and language:

.. code-block:: python
   from pyjokes import Category #Fun is already there.
   
   fun.rand_joke(category=Category.CHUCK)
   fun.rand_joke(category=Category.NEUTRAL, language="en")

The available categories are:

+-----------+--------------------------------------+
| Category  | Description                          |
+===========+======================================+
| ALL       | All available joke categories.       |
+-----------+--------------------------------------+
| NEUTRAL   | Neutral jokes.                       |
+-----------+--------------------------------------+
| CHUCK     | Chuck Norris jokes.                  |
+-----------+--------------------------------------+

All Jokes
~~~~~~~~~

Use ``all_jokes()`` to retrieve every joke in a selected category.

.. code-block:: python

   jokes = fun.all_jokes()
   print(jokes)

Jokes are returned as a single string, with each joke separated
by a newline.

Jokenator
~~~~~~~~~

Use ``jokenator()`` to retrieve jokes individually through an iterator.

.. code-block:: python

   for joke in fun.jokenator():
       print(joke)

You can also specify a category:

.. code-block:: python

   for joke in fun.jokenator(category=Category.NEUTRAL):
       print(joke)

Unlike ``rand_joke()`` and ``all_jokes()``, this method yields
individual jokes rather than automatically printing them through
the configured Printer.

Cowsay
------

PyIOKitX integrates with Cowsay to generate ASCII speech bubbles
using different characters.

Display a Message
~~~~~~~~~~~~~~~~~

Use ``cowzy()`` to display a message using a selected character.

.. code-block:: python

   fun.cowzy("Hello from PyIOKitX!")

You can specify a different character:

.. code-block:: python

   fun.cowzy("Python is awesome!", character="dragon")

Available Characters
~~~~~~~~~~~~~~~~~~~~

Use ``characters()`` to retrieve the available Cowsay characters.

.. code-block:: python

   available = fun.characters()

   print(available)

Random Character
~~~~~~~~~~~~~~~~

Use ``random_cow()`` to select a random character automatically.

.. code-block:: python

   fun.random_cow("You never know what will appear!")

Alternative Eye Style
~~~~~~~~~~~~~~~~~~~~~

Use ``cowthink()`` to generate Cowsay output with an alternative
eye style.

.. code-block:: python

   fun.cowthink("I wonder what Python is doing...")

.. note::

   ``cowthink()`` currently changes the character's eyes to ``oo``.
   It does not generate a separate Cowsay thought-bubble format.

Pokémon
-------

PyIOKitX provides optional integration with Pokémon-related utilities.

Pokémon Avatar
~~~~~~~~~~~~~~

Use ``pokemon_avatar()`` to retrieve an ASCII Pokémon avatar.

.. code-block:: python

   avatar = fun.pokemon_avatar("pikachu")
   print(avatar)

The method accepts a Pokémon name or identifier.

Random Pokémon
~~~~~~~~~~~~~~

Use ``pokemon_random()`` to retrieve information about a randomly
selected Pokémon.

.. code-block:: python

   pokemon = fun.pokemon_random()

   print(pokemon)

The method returns a dictionary containing information about
the selected Pokémon.

Random Fun
----------

The ``Fun`` class includes several built-in entertainment utilities
that do not require additional dependencies.

Magic 8 Ball
~~~~~~~~~~~~

Use ``magic_8_ball()`` to generate a random Magic 8 Ball response.

.. code-block:: python

   answer = fun.magic_8_ball("Will I finish my project?")
   print(answer)

.. note::

   The question is checked to ensure it is not empty, but it does
   not influence the randomly selected response.

Fortune Generator
~~~~~~~~~~~~~~~~~

Use ``fortune()`` to generate a random fictional fortune.

.. code-block:: python

   print(fun.fortune())

Text Transformations
--------------------

PyIOKitX includes several methods for transforming strings.

Mock
~~~~

Use ``mock()`` to alternate uppercase and lowercase characters.

.. code-block:: python

   print(fun.mock("this is a test"))

Clapify
~~~~~~~

Use ``clapify()`` to insert clap emojis between words.

.. code-block:: python

   print(fun.clapify("Python is a great language"))

Reverse
~~~~~~~

Use ``reverse()`` to reverse a string.

.. code-block:: python

   print(fun.reverse("PyIOKitX"))

Random Utilities
----------------

The ``Fun`` class also provides several general-purpose randomisation
utilities.

Random Item
~~~~~~~~~~~

Use ``random_item()`` to select a random item from a sequence.

.. code-block:: python

   items = ["Python", "JavaScript", "Rust"]

   selected = fun.random_item(items)

   print(selected)

The sequence must contain at least one item.

Shuffle
~~~~~~~

Use ``shuffle()`` to return a randomly shuffled copy of a list.

.. code-block:: python

   numbers = [1, 2, 3, 4, 5]

   shuffled = fun.shuffle(numbers)

   print(shuffled)
   print(numbers)

The original list remains unchanged.

Coin Flip
~~~~~~~~~

Use ``coin_flip()`` to simulate a coin flip.

.. code-block:: python

   result = fun.coin_flip()

   print(result)

The result is either ``heads`` or ``tails``.

Dice Roll
~~~~~~~~~

Use ``roll_dice()`` to simulate rolling a die.

.. code-block:: python

   result = fun.roll_dice()

   print(result)

The default die has six sides.

You can specify a different number of sides:

.. code-block:: python

   print(fun.roll_dice(20))

The number of sides must be at least one.

Repeat Text
~~~~~~~~~~~

Use ``repeat_text()`` to repeat a string a specified number of times.

.. code-block:: python

   result = fun.repeat_text("Hello! ", 3)

   print(result)

This produces:

.. code-block:: text

   Hello! Hello! Hello!

Password Generator
~~~~~~~~~~~~~~~~~~

Use ``password_generator()`` to generate a random password.

.. code-block:: python

   password = fun.password_generator()

   print(password)

You can specify the password length:

.. code-block:: python

   password = fun.password_generator(length=20)

The generated password contains:

* At least one digit.
* At least one lowercase letter.
* At least one uppercase letter.

The generator uses Python's ``secrets`` module for secure
random selection.

.. important::

   Generated passwords should still be stored securely.
   Avoid displaying or logging passwords unnecessarily.

Web Utilities
-------------

The ``Fun`` class includes utilities that open websites in the
default web browser.

Random XKCD Comic
~~~~~~~~~~~~~~~~~

Use ``xkcd()`` to open a random XKCD comic.

.. code-block:: python

   fun.xkcd()

Secret
~~~~~~

Use ``secret()`` to open a surprise YouTube video.

.. code-block:: python

   fun.secret()

Both methods return a boolean indicating whether the browser
successfully accepted the request.

Complete Example
----------------

The following example demonstrates several features of the
``Fun`` class together.

.. code-block:: python

   from pyiokit import Fun, Printer

   printer = Printer()
   fun = Fun(printer=printer)

   printer.banner("PYIOKITX FUN")

   printer.divider("Random Fun")

   fun.fortune()
   fun.rand_joke()
   fun.magic_8_ball("Will I learn Python?")

   printer.divider("Text Transformations")

   fun.mock("Hello World")
   fun.clapify("PyIOKitX is awesome")
   fun.reverse("Python")

   printer.divider("Random Utilities")

   printer.printl(f"Coin: {fun.coin_flip()}")
   printer.printl(f"Dice: {fun.roll_dice()}")
   printer.printl(f"Password: {fun.password_generator(16)}")

   printer.divider("Cowsay")

   fun.cowzy("Welcome to PyIOKitX!")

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

Related Documentation
---------------------

* :doc:`Printer tutorial <printer>` - Learn how to create colourful
  and interactive terminal applications.
* :doc:`Color reference <color>` - Explore how colors work in PyIOKitX.
* :doc:`ASCII guide <ascii>` - ASCII implementations in PyIOKitX.
* :doc:`Logger guide <logger>` - A guide to logging with PyIOKitX.
* :doc:`Usage guide <usage>` - Explore the general usage of PyIOKitX.
* :doc:`System reference <system>` - Explore the system class, a binding of os, sys, shutil, and platform.
* :doc:`Utils reference <utils>` - Explore the general-purpose utilities in PyIOKitX

