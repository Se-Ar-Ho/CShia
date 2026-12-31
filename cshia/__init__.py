"""
CShia — Control Shia
A tiny, human-friendly DSL for Android automation, written in Python.
"""

from .core import Shia
from .errors import (
    CShiaError,
    PlatformError,
    LexerError,
    ParseError,
    CommandError,
)

__version__ = "0.1.0"
__all__ = [
    "Shia",
    "CShiaError",
    "PlatformError",
    "LexerError",
    "ParseError",
    "CommandError",
    "__version__",
]
