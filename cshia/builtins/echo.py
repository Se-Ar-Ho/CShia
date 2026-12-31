from ..parser import Command


def handle(cmd: Command) -> str:
    text = " ".join(cmd.positional) if cmd.positional else cmd.params.get("text", "")
    return text
