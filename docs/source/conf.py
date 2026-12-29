import sys
from pathlib import Path

sys.path.insert(0, str((Path(__file__).resolve().parents[2] / "src")))

project = "PyIOKitX"
copyright = "2026, Om Patel"
author = "Om Patel"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

autosummary_generate = True
autodoc_typehints = "description"

autodoc_mock_imports = [
    "pokemon",
    "cowsay",
    "pyjokes",
    "requests",
    "psutil",
    "dns",
]

html_theme = "furo"