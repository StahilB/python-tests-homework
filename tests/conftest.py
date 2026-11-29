import pytest


@pytest.fixture
def books_and_shelves():
    books = [
        {'number': 'P-1234', 'title': 'Евгений Онегин', 'author': 'Александр Пушкин'},
        {'number': 'F-88006', 'title': 'Властелин колец', 'author': 'Джон Р. Р. Толкин'},
        {'number': 'D-1122', 'title': 'Безмолвный свидетель', 'author': 'Агата Кристи'},
    ]
    directories = {
        '1': ['P-1234', 'F-88006'],
        '2': ['D-1122'],
        '3': [],
    }
    return books, directories
