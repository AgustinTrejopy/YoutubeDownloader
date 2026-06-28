from pathlib import Path

from app.services.file_service import FileService
from app.utils.file_utils import sanitize_filename


def test_sanitize_removes_invalid_chars():
    assert sanitize_filename('a/b:c*d?"e') == "abcde"


def test_sanitize_collapses_spaces_and_trims():
    assert sanitize_filename("  hola   mundo  ") == "hola mundo"


def test_sanitize_fallback_on_empty():
    assert sanitize_filename("") == "download"
    assert sanitize_filename("...") == "download"


def test_unique_path_avoids_overwrite(tmp_path):
    fs = FileService()
    (tmp_path / "song.mp3").write_text("x")
    result = fs.unique_path(tmp_path, "song", "mp3")
    assert result == tmp_path / "song (1).mp3"


def test_resolve_output_folder_creates_dir(tmp_path):
    fs = FileService()
    target = tmp_path / "nueva"
    result = fs.resolve_output_folder(str(target))
    assert result.exists()
    assert isinstance(result, Path)
