"""Locations for new working files and existing private data."""

from pathlib import Path

WORK_DIR = "back_up"
LEGACY_WORK_DIR = ".local"
PRIVATE_DIRS = (WORK_DIR, LEGACY_WORK_DIR)


def private_path(root, value):
    root = Path(root).resolve()
    path = (root / value).resolve()
    if not path.is_relative_to(root):
        raise ValueError("Private path escapes the project")
    if not any(path.is_relative_to(root / directory) for directory in PRIVATE_DIRS):
        raise ValueError("Private files must remain under back_up/ or .local/")
    return path
