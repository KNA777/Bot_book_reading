import logging
import os

logger = logging.getLogger(__name__)


# Функция, возвращающая строку с текстом страницы и её размер
def _get_part_text(text: str, start: int, page_size: int) -> tuple[str, int]:
    end_signs = ",.!:;?"
    max_end = min(len(text), start + page_size)
    chunk = text[start:max_end]

    last_good = -1
    i = 0
    while i < len(chunk):
        if chunk[i] in end_signs:
            while i + 1 < len(chunk) and chunk[i + 1] in end_signs:
                i += 1
            seq_end = i

            after_seq = start + seq_end + 1
            if (
                    after_seq == len(text)
                    or text[after_seq].isspace()
                    or text[after_seq].isalpha()
            ):
                last_good = seq_end
        i += 1

    if last_good != -1:
        page_text = chunk[: last_good + 1]
    else:
        page_text = chunk

    return page_text, len(page_text)


# Функция, формирующая словарь книги
def prepare_book(path: str, page_size: int = 1050) -> dict[int, str]:
    book = {}
    key = 1
    with open("book/book.txt", mode="r", encoding="utf-8") as file:
        text = file.read()

        while text:
            page_text, len_page = _get_part_text(text=text, start=0, page_size=page_size)
            book[key] = page_text.lstrip()
            text = text[len_page:]
            key += 1
    return book
