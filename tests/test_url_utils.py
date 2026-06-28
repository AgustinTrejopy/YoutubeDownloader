from app.utils.url_utils import is_valid_youtube_url, normalize_url


def test_rejects_empty_and_blank():
    assert not is_valid_youtube_url("")
    assert not is_valid_youtube_url("   ")
    assert not is_valid_youtube_url(None)  # type: ignore[arg-type]


def test_rejects_non_url_text():
    assert not is_valid_youtube_url("esto no es una url")
    assert not is_valid_youtube_url("ftp://youtube.com/watch?v=x")


def test_rejects_non_youtube_host():
    assert not is_valid_youtube_url("https://vimeo.com/12345")
    assert not is_valid_youtube_url("https://example.com")


def test_accepts_valid_youtube_urls():
    assert is_valid_youtube_url("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    assert is_valid_youtube_url("https://youtu.be/dQw4w9WgXcQ")
    assert is_valid_youtube_url("http://m.youtube.com/watch?v=abc")


def test_normalize_strips_whitespace():
    assert normalize_url("  https://youtu.be/x  ") == "https://youtu.be/x"
