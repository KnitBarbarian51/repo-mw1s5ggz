"""Tests for file_utils module."""

import os
import tempfile

import pytest

from src.utils.file_utils import (
    _sanitize_path,
    ensure_directory,
    get_file_extension,
    get_file_size,
    list_files,
    read_csv,
    read_json,
    read_lines,
    safe_delete,
    write_csv,
    write_json,
    write_lines,
)


@pytest.fixture
def tmp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as d:
        yield d


class TestReadWriteJson:
    def test_write_and_read(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.json")
        data = {"key": "value", "nums": [1, 2, 3]}
        write_json(path, data)
        result = read_json(path)
        assert result == data

    def test_write_creates_subdirectory(self, tmp_dir):
        path = os.path.join(tmp_dir, "sub", "dir", "data.json")
        write_json(path, [1, 2])
        assert read_json(path) == [1, 2]

    def test_read_missing_file_raises(self):
        with pytest.raises(FileNotFoundError):
            read_json("/nonexistent/path.json")

    def test_write_json_indent(self, tmp_dir):
        path = os.path.join(tmp_dir, "indented.json")
        write_json(path, {"a": 1}, indent=4)
        with open(path) as f:
            content = f.read()
        assert "    " in content


class TestReadWriteCsv:
    def test_write_and_read_with_header(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.csv")
        data = [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]
        write_csv(path, data)
        result = read_csv(path)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"
        assert result[1]["age"] == "25"

    def test_read_without_header(self, tmp_dir):
        path = os.path.join(tmp_dir, "no_header.csv")
        with open(path, "w") as f:
            f.write("a,b,c\n1,2,3\n")
        result = read_csv(path, has_header=False)
        assert len(result) == 2
        assert result[0] == {"0": "a", "1": "b", "2": "c"}

    def test_write_empty_data(self, tmp_dir):
        path = os.path.join(tmp_dir, "empty.csv")
        write_csv(path, [])
        assert not os.path.exists(path)

    def test_write_csv_with_fieldnames(self, tmp_dir):
        path = os.path.join(tmp_dir, "ordered.csv")
        data = [{"b": "2", "a": "1"}]
        write_csv(path, data, fieldnames=["a", "b"])
        result = read_csv(path)
        assert list(result[0].keys()) == ["a", "b"]


class TestReadWriteLines:
    def test_write_and_read(self, tmp_dir):
        path = os.path.join(tmp_dir, "lines.txt")
        lines = ["hello", "world", "foo"]
        write_lines(path, lines)
        result = read_lines(path)
        assert result == lines

    def test_read_without_strip(self, tmp_dir):
        path = os.path.join(tmp_dir, "lines.txt")
        with open(path, "w") as f:
            f.write("  hello  \n  world  \n")
        result = read_lines(path, strip=False)
        assert result[0] == "  hello  \n"

    def test_write_creates_subdirectory(self, tmp_dir):
        path = os.path.join(tmp_dir, "sub", "lines.txt")
        write_lines(path, ["a"])
        assert read_lines(path) == ["a"]


class TestGetFileSize:
    def test_basic(self, tmp_dir):
        path = os.path.join(tmp_dir, "sized.txt")
        with open(path, "w") as f:
            f.write("12345")
        assert get_file_size(path) == 5

    def test_missing_file_raises(self):
        with pytest.raises(OSError):
            get_file_size("/nonexistent/file.txt")


class TestGetFileExtension:
    def test_common_extensions(self):
        assert get_file_extension("photo.jpg") == "jpg"
        assert get_file_extension("script.py") == "py"
        assert get_file_extension("archive.tar.gz") == "gz"

    def test_no_extension(self):
        assert get_file_extension("Makefile") == ""

    def test_hidden_file(self):
        assert get_file_extension(".gitignore") == ""


class TestEnsureDirectory:
    def test_creates_nested(self, tmp_dir):
        path = os.path.join(tmp_dir, "a", "b", "c")
        result = ensure_directory(path)
        assert os.path.isdir(path)
        assert result == path

    def test_existing_dir(self, tmp_dir):
        result = ensure_directory(tmp_dir)
        assert result == tmp_dir


class TestListFiles:
    def test_list_all_files(self, tmp_dir):
        for name in ["a.txt", "b.py", "c.txt"]:
            with open(os.path.join(tmp_dir, name), "w") as f:
                f.write("")
        files = list_files(tmp_dir)
        assert len(files) == 3

    def test_filter_by_extension(self, tmp_dir):
        for name in ["a.txt", "b.py", "c.txt"]:
            with open(os.path.join(tmp_dir, name), "w") as f:
                f.write("")
        files = list_files(tmp_dir, extension="txt")
        assert len(files) == 2
        assert all(f.endswith(".txt") for f in files)

    def test_recursive(self, tmp_dir):
        sub = os.path.join(tmp_dir, "sub")
        os.makedirs(sub)
        with open(os.path.join(tmp_dir, "a.txt"), "w") as f:
            f.write("")
        with open(os.path.join(sub, "b.txt"), "w") as f:
            f.write("")
        files = list_files(tmp_dir, recursive=True)
        assert len(files) == 2

    def test_nonexistent_directory_raises(self):
        with pytest.raises(FileNotFoundError):
            list_files("/nonexistent/dir")


class TestSafeDelete:
    def test_delete_existing(self, tmp_dir):
        path = os.path.join(tmp_dir, "deleteme.txt")
        with open(path, "w") as f:
            f.write("temp")
        assert safe_delete(path) is True
        assert not os.path.exists(path)

    def test_delete_nonexistent(self, tmp_dir):
        path = os.path.join(tmp_dir, "nofile.txt")
        assert safe_delete(path) is False


class TestSanitizePath:
    def test_null_byte_rejected(self):
        with pytest.raises(ValueError, match="null bytes"):
            _sanitize_path("/tmp/evil\x00.txt")

    def test_normpath_applied(self):
        assert _sanitize_path("/a/b/../c") == os.path.normpath("/a/b/../c")

    def test_normal_path_unchanged(self):
        assert _sanitize_path("/tmp/safe.txt") == "/tmp/safe.txt"


class TestPathTraversalProtection:
    def test_read_json_rejects_null_byte(self):
        with pytest.raises(ValueError, match="null bytes"):
            read_json("/tmp/data\x00.json")

    def test_write_json_rejects_null_byte(self, tmp_dir):
        with pytest.raises(ValueError, match="null bytes"):
            write_json(os.path.join(tmp_dir, "f\x00.json"), {})

    def test_read_csv_rejects_null_byte(self):
        with pytest.raises(ValueError, match="null bytes"):
            read_csv("/tmp/data\x00.csv")

    def test_write_csv_rejects_null_byte(self, tmp_dir):
        with pytest.raises(ValueError, match="null bytes"):
            write_csv(os.path.join(tmp_dir, "f\x00.csv"), [{"a": "1"}])

    def test_read_lines_rejects_null_byte(self):
        with pytest.raises(ValueError, match="null bytes"):
            read_lines("/tmp/f\x00.txt")

    def test_write_lines_rejects_null_byte(self, tmp_dir):
        with pytest.raises(ValueError, match="null bytes"):
            write_lines(os.path.join(tmp_dir, "f\x00.txt"), ["hi"])

    def test_get_file_size_rejects_null_byte(self):
        with pytest.raises(ValueError, match="null bytes"):
            get_file_size("/tmp/f\x00.txt")

    def test_ensure_directory_rejects_null_byte(self):
        with pytest.raises(ValueError, match="null bytes"):
            ensure_directory("/tmp/d\x00ir")

    def test_list_files_rejects_null_byte(self):
        with pytest.raises(ValueError, match="null bytes"):
            list_files("/tmp/d\x00ir")

    def test_safe_delete_rejects_null_byte(self):
        with pytest.raises(ValueError, match="null bytes"):
            safe_delete("/tmp/f\x00.txt")
