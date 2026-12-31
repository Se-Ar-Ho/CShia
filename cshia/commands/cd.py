"""Filesystem commands (cd ...)."""

from __future__ import annotations

import os
import shutil
from pathlib import Path

from ..errors import CommandError
from ..parser import Command


def _require(cmd: Command, *keys: str) -> None:
    for k in keys:
        if k not in cmd.params:
            raise CommandError(f"Missing parameter: '{k}'")


def handle(cmd: Command) -> str:
    verb = (cmd.verb or "").lower()
    subject = (cmd.subject or "").lower()

    if verb == "create" and subject == "folder":
        return _create_folder(cmd)
    if verb == "delete" and subject == "folder":
        return _delete_folder(cmd)
    if verb == "create" and subject == "file":
        return _create_file(cmd)
    if verb == "read" and subject == "file":
        return _read_file(cmd)
    if verb == "delete" and subject == "file":
        return _delete_file(cmd)
    if verb == "list":
        return _list(cmd)
    if verb == "copy":
        return _copy(cmd)
    if verb == "move":
        return _move(cmd)

    raise CommandError(f"Unknown cd verb/subject: {verb!r} {subject!r}")


def _create_folder(cmd: Command) -> str:
    _require(cmd, "path", "name")
    target = Path(cmd.params["path"]) / cmd.params["name"]
    target.mkdir(parents=True, exist_ok=True)
    return f"[OK] Folder created: {target}"


def _delete_folder(cmd: Command) -> str:
    _require(cmd, "path", "name")
    target = Path(cmd.params["path"]) / cmd.params["name"]
    if not target.exists():
        raise CommandError(f"Folder not found: {target}")
    shutil.rmtree(target)
    return f"[OK] Folder deleted: {target}"


def _create_file(cmd: Command) -> str:
    _require(cmd, "path", "name", "content")
    target = Path(cmd.params["path"]) / cmd.params["name"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(cmd.params["content"], encoding="utf-8")
    return f"[OK] File written: {target}"


def _read_file(cmd: Command) -> str:
    _require(cmd, "path", "name")
    target = Path(cmd.params["path"]) / cmd.params["name"]
    if not target.is_file():
        raise CommandError(f"File not found: {target}")
    return target.read_text(encoding="utf-8")


def _delete_file(cmd: Command) -> str:
    _require(cmd, "path", "name")
    target = Path(cmd.params["path"]) / cmd.params["name"]
    if not target.is_file():
        raise CommandError(f"File not found: {target}")
    target.unlink()
    return f"[OK] File deleted: {target}"


def _list(cmd: Command) -> str:
    _require(cmd, "path")
    target = Path(cmd.params["path"])
    if not target.is_dir():
        raise CommandError(f"Not a directory: {target}")
    entries = sorted(os.listdir(target))
    if not entries:
        return "(empty)"
    return "\n".join(entries)


def _copy(cmd: Command) -> str:
    _require(cmd, "from", "to")
    src, dst = Path(cmd.params["from"]), Path(cmd.params["to"])
    if not src.exists():
        raise CommandError(f"Source not found: {src}")
    if src.is_dir():
        shutil.copytree(src, dst)
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return f"[OK] Copied: {src} -> {dst}"


def _move(cmd: Command) -> str:
    _require(cmd, "from", "to")
    src, dst = Path(cmd.params["from"]), Path(cmd.params["to"])
    if not src.exists():
        raise CommandError(f"Source not found: {src}")
    shutil.move(str(src), str(dst))
    return f"[OK] Moved: {src} -> {dst}"
