"""Optional command-line entry point (`CShia`)."""

from __future__ import annotations

import sys

from .core import Shia
from .errors import CShiaError


def main() -> int:
    try:
        Shia().run()
    except CShiaError as e:
        print(f"[CShia] {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
