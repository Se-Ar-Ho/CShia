"""Detect where CShia is running and whether an Android target exists."""

from __future__ import annotations

import os
import shutil
import subprocess


def _has_env(key: str) -> bool:
    return bool(os.environ.get(key))


def _adb_device_available() -> bool:
    """Return True if `adb` is installed and at least one device is online."""
    adb = shutil.which("adb")
    if not adb:
        return False
    try:
        out = subprocess.run(
            [adb, "devices"],
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return False
    for line in out.splitlines()[1:]:
        parts = line.split()
        if len(parts) >= 2 and parts[1] == "device":
            return True
    return False


def detect_target() -> str:
    """
    Return one of:
      - 'android-local' : running inside Android (Termux, Pydroid, ...)
      - 'android-adb'   : a PC with an Android device attached via ADB
      - 'unsupported'   : neither
    """
    if _has_env("ANDROID_ROOT") or _has_env("ANDROID_DATA"):
        return "android-local"
    if _adb_device_available():
        return "android-adb"
    return "unsupported"
