"""Два теста на assert. Код берётся из собранного файла svc.pyz, а не из исходников."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "svc.pyz"))

import app  # noqa: E402
from app.notes import clean  # noqa: E402
from app.server import route  # noqa: E402

assert "svc.pyz" in app.__file__, "тесты должны проверять собранный артефакт"


def test_clean():
    assert clean("  купить   хлеб ") == "купить хлеб"


def test_empty_note_is_rejected():
    assert route("POST", "/notes", b'{"text": "  "}')[0] == 400


for test in (test_clean, test_empty_note_is_rejected):
    test()
    print("OK", test.__name__)
