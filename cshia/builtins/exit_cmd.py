from ..parser import Command


def handle(cmd: Command) -> str:
    # The REPL intercepts exit words before calling the interpreter,
    # so this handler should rarely run.
    return ""
