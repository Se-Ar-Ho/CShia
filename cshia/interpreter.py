"""Execute parsed Commands against the target backend."""

from __future__ import annotations

from typing import Callable, Dict, List

from .errors import CommandError
from .parser import Command, parse_line

# handler signature: (cmd: Command) -> None | str
Handler = Callable[[Command], "str | None"]


class Interpreter:
    def __init__(self, target: str):
        self.target = target
        self._handlers: Dict[str, Handler] = {}
        self._register_defaults()

    # ---- registration -----------------------------------------------------
    def register(self, action: str, handler: Handler) -> None:
        self._handlers[action] = handler

    def _register_defaults(self) -> None:
        from .builtins import echo, color, help_cmd, exit_cmd
        from .commands import cd, sys

        self.register("echo",  echo.handle)
        self.register("color", color.handle)
        self.register("help",  help_cmd.handle)
        self.register("cd",    cd.handle)
        self.register("sys",   sys.handle)
        # exit is handled by the REPL loop but we register a harmless stub
        self.register("finish", exit_cmd.handle)
        self.register("close",  exit_cmd.handle)
        self.register("exit",   exit_cmd.handle)
        self.register("quit",   exit_cmd.handle)

    # ---- execution --------------------------------------------------------
    def run_line(self, line: str) -> List[str]:
        """Execute one logical line (may contain `;`-separated commands)."""
        outputs: List[str] = []
        for cmd in parse_line(line):
            handler = self._handlers.get(cmd.action)
            if handler is None:
                raise CommandError(f"Unknown action: '{cmd.action}'")
            result = handler(cmd)
            if result:
                outputs.append(result)
        return outputs
