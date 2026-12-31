import json
from collections.abc import Sequence
from pathlib import Path
from typing import Final, TypedDict

BOOKS_FILE: Final = Path(__file__).parent / "books.json"


class Book(TypedDict):
    title: str
    pages: int
    read: bool


books: list[Book] = [
    {"title": "Dune", "pages": 412, "read": True},
    {"title": "Emma", "pages": 474, "read": False},
    {"title": "Coraline", "pages": 162, "read": False},
]


def save_books(books: Sequence[Book], path: Path) -> None:
    """Write books to path as JSON, replacing any existing contents."""
    path.write_text(json.dumps(books, indent=2), encoding="utf-8")


def load_books(path: Path) -> list[Book]:
    """Load books from the JSON file at path, or return [] if the path doesn't exist."""
    if not path.exists():
        return []

    return json.loads(path.read_text(encoding="utf-8"))


save_books(books, BOOKS_FILE)
loaded: list[Book] = load_books(BOOKS_FILE)
# print(loaded)
# print(len(loaded))

MIN_PAGES: Final = 1
MAX_PAGES: Final = 5000


def parse_pages(text: str) -> int:
    if not text:
        raise ValueError("No text provided")
    try:
        pages: int = int(text)
    except ValueError:
        raise ValueError(
            f"'{text}' is an invalid input. You must enter a whole number."
        ) from None
    if not MIN_PAGES <= pages <= MAX_PAGES:
        raise ValueError(
            f"Outside the permitted range {MIN_PAGES} to {MAX_PAGES} pages."
        )
    return pages


# print(parse_pages("300"))
print(parse_pages("lots"))
# print(parse_pages("0"))
