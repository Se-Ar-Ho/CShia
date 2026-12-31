"""Shia - the public entry point."""

from __future__ import annotations

from typing import List

from .errors import CShiaError, PlatformError
from .interpreter import Interpreter
from .platform_check import detect_target

EXIT_WORDS = {"finish", "close", "exit", "quit"}
EXIT_PHRASES = {("shia", "end")}


class Shia:
    """
    Main class.

    Usage:
        shia = Shia()
        shia.run()          # interactive REPL, blocks until the user exits
    """

    def __init__(self, *, force_target: str | None = None) -> None:
        target = force_target or detect_target()
        if target == "unsupported":
            raise PlatformError(
                "No Android target found.\n"
                "  - Run CShia inside Termux/Pydroid on the device, OR\n"
                "  - Connect an Android device via ADB (USB debugging on)."
            )
        self.target = target
        self.interp = Interpreter(target)

    # ---- public API -------------------------------------------------------
    def run(self) -> None:
        """Start the interactive REPL and block until the user exits."""
        print(f"CShia v0.1.0 — target: {self.target}")
        print("Type 'help' for commands, 'finish' to exit.\n")
        buffer: List[str] = []
        while True:
            prompt = "shia> " if not buffer else "...   "
            try:
                line = input(prompt)
            except EOFError:
                print("\nBye! 👋")
                break
            except KeyboardInterrupt:
                print("\n(Bye! 👋)")
                break

            stripped = line.strip()

            # --- exit detection ---
            if not buffer and self._is_exit(stripped):
                print("Bye! 👋")
                break

            # --- continuation ---
            if stripped.endswith("\\"):
                buffer.append(stripped[:-1])
                continue
            buffer.append(stripped)
            full = " ".join(buffer).strip()
            buffer.clear()
            if not full or full.startswith("#"):
                continue

            try:
                outputs = self.interp.run_line(full)
                for out in outputs:
                    print(out)
            except CShiaError as e:
                print(f"[Error] {e}")
            except Exception as e:  # noqa: BLE001
                print(f"[Unexpected] {type(e).__name__}: {e}")

    # ---- helpers ----------------------------------------------------------
    @staticmethod
    def _is_exit(line: str) -> bool:
        if not line:
            return False
        low = line.lower()
        if low in EXIT_WORDS:
            return True
        parts = tuple(low.split())
        return parts in EXIT_PHRASES
