"""System info commands (sys ...)."""

from __future__ import annotations

import os
import platform
import shutil

from ..errors import CommandError
from ..parser import Command


def handle(cmd: Command) -> str:
    verb = (cmd.verb or "").lower()
    if verb == "info":
        return _info()
    if verb == "storage":
        return _storage()
    raise CommandError(f"Unknown sys verb: {verb!r}")


def _info() -> str:
    return (
        f"OS:        {platform.system()} {platform.release()}\n"
        f"Python:    {platform.python_version()}\n"
        f"Machine:   {platform.machine()}"
    )


def _storage() -> str:
    total, used, free = shutil.disk_usage(os.getcwd())
    gb = 1024 ** 3
    return (
        f"Total: {total / gb:.2f} GB\n"
        f"Used:  {used  / gb:.2f} GB\n"
        f"Free:  {free  / gb:.2f} GB"
    )
