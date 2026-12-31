"""Turn tokens into a Command AST."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

from .errors import ParseError
from .lexer import Token, tokenize


@dataclass
class Command:
    action: str                              # e.g. "cd", "sys", "color"
    verb: str | None = None                  # e.g. "create", "info"
    subject: str | None = None               # e.g. "folder", "file"
    params: Dict[str, str] = field(default_factory=dict)
    positional: List[str] = field(default_factory=list)


def _tokens_to_command(tokens: List[Token]) -> Command:
    if not tokens:
        raise ParseError("Empty command")

    # First WORD is the action.
    if tokens[0].kind != "WORD":
        raise ParseError("Command must start with an action name")

    action = tokens[0].value
    rest = tokens[1:]

    verb: str | None = None
    subject: str | None = None
    params: Dict[str, str] = {}
    positional: List[str] = []

    idx = 0
    # Optional verb (second WORD, unless followed by '=')
    if idx < len(rest) and rest[idx].kind == "WORD":
        nxt = rest[idx + 1] if idx + 1 < len(rest) else None
        if nxt is None or nxt.kind != "EQUALS":
            verb = rest[idx].value
            idx += 1
    # Optional subject (next WORD, unless followed by '=')
    if idx < len(rest) and rest[idx].kind == "WORD":
        nxt = rest[idx + 1] if idx + 1 < len(rest) else None
        if nxt is None or nxt.kind != "EQUALS":
            subject = rest[idx].value
            idx += 1

    # Now key = value pairs and/or positional literals.
    while idx < len(rest):
        tok = rest[idx]
        if tok.kind == "WORD":
            nxt = rest[idx + 1] if idx + 1 < len(rest) else None
            if nxt is not None and nxt.kind == "EQUALS":
                if idx + 2 >= len(rest):
                    raise ParseError(f"Missing value for key '{tok.value}'")
                val = rest[idx + 2]
                if val.kind not in ("WORD", "STRING"):
                    raise ParseError(f"Invalid value for key '{tok.value}'")
                params[tok.value] = val.value
                idx += 3
                continue
            positional.append(tok.value)
            idx += 1
            continue
        if tok.kind == "STRING":
            positional.append(tok.value)
            idx += 1
            continue
        raise ParseError(f"Unexpected token '{tok.value}' at column {tok.col + 1}")

    return Command(action=action, verb=verb, subject=subject,
                   params=params, positional=positional)


def parse_line(line: str) -> List[Command]:
    """Parse one physical line; `;` separates commands."""
    commands: List[Command] = []
    current: List[Token] = []
    for tok in tokenize(line):
        if tok.kind == "SEMICOLON":
            if current:
                commands.append(_tokens_to_command(current))
                current = []
            continue
        current.append(tok)
    if current:
        commands.append(_tokens_to_command(current))
    return commands
