"""Tokenizer for the CShia DSL."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

from .errors import LexerError


@dataclass(frozen=True)
class Token:
    kind: str    # WORD | STRING | EQUALS | SEMICOLON
    value: str
    col: int


def tokenize(line: str) -> List[Token]:
    """Tokenize a single logical line (no newlines inside)."""
    tokens: List[Token] = []
    i, n = 0, len(line)
    while i < n:
        ch = line[i]
        if ch in " \t":
            i += 1
            continue
        if ch == "#":
            break                                    # comment to end of line
        if ch == "=":
            tokens.append(Token("EQUALS", "=", i))
            i += 1
            continue
        if ch == ";":
            tokens.append(Token("SEMICOLON", ";", i))
            i += 1
            continue
        if ch in ('"', "'"):
            quote = ch
            j = i + 1
            buf = []
            while j < n and line[j] != quote:
                if line[j] == "\\" and j + 1 < n:
                    nxt = line[j + 1]
                    buf.append({"n": "\n", "t": "\t", "\\": "\\",
                                '"': '"', "'": "'"}.get(nxt, nxt))
                    j += 2
                else:
                    buf.append(line[j])
                    j += 1
            if j >= n:
                raise LexerError(f"Unterminated string starting at column {i + 1}")
            tokens.append(Token("STRING", "".join(buf), i))
            i = j + 1
            continue
        # bare word
        j = i
        while j < n and line[j] not in " \t=;\"'#":
            j += 1
        tokens.append(Token("WORD", line[i:j], i))
        i = j
    return tokens
