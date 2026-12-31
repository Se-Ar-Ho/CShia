"""CShia exception hierarchy."""


class CShiaError(Exception):
    """Base class for all CShia errors."""


class PlatformError(CShiaError):
    """Raised when no supported Android target is available."""


class LexerError(CShiaError):
    """Raised when the lexer encounters invalid input."""


class ParseError(CShiaError):
    """Raised when the parser cannot build a command."""


class CommandError(CShiaError):
    """Raised when a command fails at runtime."""
