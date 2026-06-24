"""File handling utility functions."""

import csv
import json
import os
from typing import Any, Dict, List, Optional


def _sanitize_path(filepath: str) -> str:
    """Validate and normalize a file path to prevent path-traversal attacks.

    Rejects paths containing null bytes and normalizes the path to resolve
    ``..`` segments. Callers that need to confine access to a specific
    directory should additionally verify that the returned path starts with
    the expected prefix.

    Raises:
        ValueError: If the path contains null bytes.
    """
    if "\x00" in filepath:
        raise ValueError("Path must not contain null bytes")
    return os.path.normpath(filepath)


def _ensure_parent_dir(filepath: str) -> None:
    """Create parent directories for *filepath* if they don't exist."""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)


def read_json(filepath: str) -> Any:
    """Read and parse a JSON file."""
    filepath = _sanitize_path(filepath)
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(filepath: str, data: Any, indent: int = 2) -> None:
    """Write data to a JSON file."""
    filepath = _sanitize_path(filepath)
    _ensure_parent_dir(filepath)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def read_csv(filepath: str, has_header: bool = True) -> List[Dict[str, str]]:
    """Read a CSV file and return a list of dictionaries.

    Args:
        filepath: Path to the CSV file.
        has_header: If True, use the first row as dictionary keys.
    """
    filepath = _sanitize_path(filepath)
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        if has_header:
            reader = csv.DictReader(f)
            return list(reader)
        reader_list = csv.reader(f)
        rows = list(reader_list)
        return [{str(i): val for i, val in enumerate(row)} for row in rows]


def write_csv(
    filepath: str,
    data: List[Dict[str, str]],
    fieldnames: Optional[List[str]] = None,
) -> None:
    """Write a list of dictionaries to a CSV file."""
    if not data:
        return
    filepath = _sanitize_path(filepath)
    _ensure_parent_dir(filepath)
    keys = fieldnames or list(data[0].keys())
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)


def read_lines(filepath: str, strip: bool = True) -> List[str]:
    """Read a file and return a list of lines."""
    filepath = _sanitize_path(filepath)
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()
    if strip:
        return [line.strip() for line in lines]
    return lines


def write_lines(filepath: str, lines: List[str], newline: str = "\n") -> None:
    """Write a list of strings as lines to a file."""
    filepath = _sanitize_path(filepath)
    _ensure_parent_dir(filepath)
    with open(filepath, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + newline)


def get_file_size(filepath: str) -> int:
    """Get the file size in bytes."""
    filepath = _sanitize_path(filepath)
    return os.path.getsize(filepath)


def get_file_extension(filepath: str) -> str:
    """Get the file extension (without the leading dot)."""
    filepath = _sanitize_path(filepath)
    _, ext = os.path.splitext(filepath)
    return ext.lstrip(".")


def ensure_directory(path: str) -> str:
    """Ensure a directory exists, creating it if necessary. Returns the path."""
    path = _sanitize_path(path)
    os.makedirs(path, exist_ok=True)
    return path


def list_files(
    directory: str,
    extension: Optional[str] = None,
    recursive: bool = False,
) -> List[str]:
    """List files in a directory, optionally filtering by extension.

    Args:
        directory: The directory to list.
        extension: Optional file extension filter (without dot).
        recursive: If True, search subdirectories.
    """
    directory = _sanitize_path(directory)
    if not os.path.isdir(directory):
        raise FileNotFoundError(f"Directory not found: {directory}")
    files: List[str] = []
    if recursive:
        for root, _, filenames in os.walk(directory):
            for filename in filenames:
                if extension is None or filename.endswith(f".{extension}"):
                    files.append(os.path.join(root, filename))
    else:
        for entry in os.listdir(directory):
            full_path = os.path.join(directory, entry)
            if os.path.isfile(full_path):
                if extension is None or entry.endswith(f".{extension}"):
                    files.append(full_path)
    return sorted(files)


def safe_delete(filepath: str) -> bool:
    """Delete a file if it exists. Returns True if the file was deleted."""
    filepath = _sanitize_path(filepath)
    if os.path.isfile(filepath):
        os.remove(filepath)
        return True
    return False
