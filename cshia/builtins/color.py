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
    # Parser treats "color red test" as verb="red", positional=["test"].
    # We accept two forms:
    #   color <color> "<text>"      -> verb is the color, positional has text
    #   color <color> text = "..."  -> same, plus params
    parts = []
    color_name = None

    if cmd.verb:
        color_name = cmd.verb.lower()
    if cmd.subject:
        parts.append(cmd.subject)
    parts.extend(cmd.positional)
    if "text" in cmd.params:
        parts.append(cmd.params["text"])

    # Fallback: if no color found in verb, try first positional
    if color_name is None and parts:
        color_name = parts.pop(0).lower()

    if not color_name or color_name not in _COLORS:
        raise CommandError(
            f"Unknown color '{color_name}'. "
            f"Allowed: {', '.join(_COLORS)}\n"
            f"Usage: color <color> \"text\""
        )

    text = " ".join(parts)
    return f"{_COLORS[color_name]}{text}{_RESET}"
