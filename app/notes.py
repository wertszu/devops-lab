"""Правила для текста заметки: чистые функции, без сети и базы."""

MAX_LENGTH = 200


def clean(text):
    """Убрать лишние пробелы; пустую или слишком длинную заметку отклонить."""
    if not isinstance(text, str):
        raise ValueError("заметка должна быть строкой")
    text = " ".join(text.split())
    if not text:
        raise ValueError("пустая заметка")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"заметка длиннее {MAX_LENGTH} символов")
    return text
