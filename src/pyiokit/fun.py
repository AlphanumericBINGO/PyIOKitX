import webbrowser
import random
from enum import Enum
from importlib import import_module
from typing import Any, Iterator


class Category(Enum):
    """Available categories for PyJokes."""

    ALL = "all"
    NEUTRAL = "neutral"
    CHUCK = "chuck"


class Fun:
    """Provides entertainment utilities and integrations for CLI applications."""

    def __init__(self, printer: Any = None) -> None:
        """Initialise Fun with an optional Printer instance.

        Args:
            printer: Optional printer used to display generated content.
        """
        self._printer = printer

    def _dependency(self, name: str) -> Any:
        """Import an optional dependency when it is needed.

        Args:
            name: Name of the module to import.

        Returns:
            The imported module.

        Raises:
            ImportError: If the dependency is not installed.
        """
        try:
            return import_module(name)
        except ImportError as exc:
            raise ImportError(
                "Install the additional dependencies using "
                "pip install 'pyiokitx[fun]'"
            ) from exc

    def _output(self, content: str) -> str:
        """Display content through the configured printer.

        Args:
            content: Text to display.

        Returns:
            The original content.
        """
        if self._printer:
            self._printer.printl(content)
        return content

    # ---------- PYJOKES ----------

    def rand_joke(self, category: Category = Category.ALL, language: str = "en") -> str:
        """Get and display a random joke from PyJokes.

        Args:
            category: Category of joke to retrieve.
            language: Language code for the joke.

        Returns:
            The selected joke.
        """
        pyjokes = self._dependency("pyjokes")
        return self._output(pyjokes.get_joke(category=category.value, language=language))

    def all_jokes(self, category: Category = Category.ALL, language: str = "en") -> str:
        """Retrieve and display all jokes in a selected category.

        Args:
            category: Category of jokes to retrieve.
            language: Language code for the jokes.

        Returns:
            All retrieved jokes joined into a single string.
        """
        pyjokes = self._dependency("pyjokes")
        jokes = "\n".join(pyjokes.get_jokes(category=category.value, language=language))
        return self._output(jokes)

    def jokenator(self, category: Category = Category.ALL, language: str = "en") -> Iterator[str]:
        """Generate jokes one at a time from PyJokes.

        Args:
            category: Category of jokes to retrieve.
            language: Language code for the jokes.

        Yields:
            Individual jokes.
        """
        yield from self._dependency("pyjokes").get_jokes(category=category.value, language=language)

    # ---------- COWSAY ----------

    def cowzy(self, message: str, character: str = "cow") -> str:
        """Display a message inside a cowsay speech bubble.

        Args:
            message: Message to display.
            character: Cowsay character to use.

        Returns:
            The generated speech bubble.
        """
        cowsay = self._dependency("cowsay")
        return self._output(cowsay.get_output_string(character, message))

    def characters(self) -> list[str]:
        """Get the available cowsay character names.

        Returns:
            A list of available character names.
        """
        return list(self._dependency("cowsay").char_names)

    def random_cow(self, message: str) -> str:
        """Display a message using a randomly selected cowsay character.

        Args:
            message: Message to display.

        Returns:
            The generated speech bubble.
        """
        return self.cowzy(message, random.choice(self.characters()))

    def cowthink(self, message: str, character: str = "cow") -> str:
        """Display a message inside a cowsay-style thought bubble.

        Args:
            message: Message to display.
            character: Cowsay character to use.

        Returns:
            The generated thought bubble.
        """
        cowsay = self._dependency("cowsay")
        return self._output(cowsay.get_output_string(character, message, eyes="oo"))

    # ---------- POKEMON ----------

    def pokemon_avatar(self, identifier: str) -> str:
        """Retrieve and display a Pokémon ASCII avatar.

        Args:
            identifier: Pokémon name or identifier.

        Returns:
            The generated Pokémon avatar.
        """
        pokemon = self._dependency("pokemon.skills")
        return self._output(pokemon.get_avatar(identifier, print_screen=False))

    def pokemon_random(self) -> dict:
        """Retrieve a randomly selected Pokémon.

        Returns:
            Information about the selected Pokémon.
        """
        pokemon = self._dependency("pokemon.master")
        return pokemon.get_pokemon(pokemons=pokemon.catch_em_all())

    # ---------- RANDOM FUN ----------

    def magic_8_ball(self, question: str) -> str:
        """Generate a random Magic 8 Ball response.

        Args:
            question: Question to ask.

        Returns:
            A randomly selected response.
        """
        if not question.strip():
            raise ValueError("question cannot be empty.")

        answers = [
            "Absolutely!",
            "Definitely!",
            "Without a doubt.",
            "It is likely.",
            "The signs point to yes.",
            "Ask again later.",
            "Cannot predict that right now.",
            "Probably not.",
            "My sources say no.",
            "Very doubtful.",
        ]

        return self._output(random.choice(answers))

    def fortune(self) -> str:
        """Generate a random fictional fortune.

        Returns:
            A randomly selected fortune.
        """
        fortunes = [
            "Something interesting is coming your way.",
            "A small step today could lead to something great.",
            "Your next idea might be your best one yet.",
            "Good things take time. Keep going.",
            "An unexpected opportunity may appear.",
            "Today is a good day to learn something new.",
            "Your curiosity will take you somewhere interesting.",
        ]

        return self._output(random.choice(fortunes))

    def mock(self, text: str) -> str:
        """Convert text into alternating uppercase and lowercase characters.

        Args:
            text: Text to transform.

        Returns:
            Text with alternating character casing.
        """
        result = "".join(
            char.upper() if index % 2 == 0 else char.lower()
            for index, char in enumerate(text)
        )
        return self._output(result)

    def clapify(self, text: str) -> str:
        """Insert clap emojis between words.

        Args:
            text: Text to transform.

        Returns:
            Text with clap emojis between words.
        """
        result = " 👏 ".join(text.split())
        return self._output(result)

    def reverse(self, text: str) -> str:
        """Reverse a string.

        Args:
            text: Text to reverse.

        Returns:
            The reversed text.
        """
        return self._output(text[::-1])

    # ---------- WEB ----------

    @staticmethod
    def xkcd() -> bool:
        """Open a random XKCD comic in the default web browser.

        Returns:
            True if the browser successfully accepted the request.
        """
        return webbrowser.open("https://c.xkcd.com/random/comic/")

    @staticmethod
    def secret() -> bool:
        """Open a surprise YouTube video in the default web browser.

        Returns:
            True if the browser successfully accepted the request.
        """
        return webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")