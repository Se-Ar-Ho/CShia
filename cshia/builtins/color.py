from ..errors import CommandError
from ..parser import Command

_COLORS = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
}
_RESET = "\033[0m"


def handle(cmd: Command) -> str:
    if not cmd.positional:
        raise CommandError("Usage: color <color> \"text\"")
    name = cmd.positional[0].lower()
    if name not in _COLORS:
        raise CommandError(
            f"Unknown color '{name}'. Allowed: {', '.join(_COLORS)}"
        )
    text = " ".join(cmd.positional[1:])
    return f"{_COLORS[name]}{text}{_RESET}"
