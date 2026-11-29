import pytest

from books import add_book, get_book, get_shelf


@pytest.mark.parametrize(
    'number, expected',
    [
        ('P-1234', 'Книга: Евгений Онегин\nАвтор: Александр Пушкин'),
        ('F-88006', 'Книга: Властелин колец\nАвтор: Джон Р. Р. Толкин'),
        ('D-1122', 'Книга: Безмолвный свидетель\nАвтор: Агата Кристи'),
        ('12345', 'Книга не найдена в базе'),
    ],
)
def test_get_book(books_and_shelves, number, expected):
    books, _ = books_and_shelves
    assert get_book(books, number) == expected


@pytest.mark.parametrize(
    'number, expected',
    [
        ('P-1234', '1'),
        ('F-88006', '1'),
        ('D-1122', '2'),
        ('12345', 'Полки с такой книгой не найдено'),
    ],
)
def test_get_shelf(books_and_shelves, number, expected):
    _, directories = books_and_shelves
    assert get_shelf(directories, number) == expected


@pytest.mark.parametrize('shelf', ['1', '3', '4'])
def test_add_book(books_and_shelves, shelf):
    books, directories = books_and_shelves
    result = add_book(books, directories, 'N-5678', 'Война и мир', 'Лев Толстой', shelf)

    assert result == f'Книга добавлена на полку: {shelf}'
    assert get_book(books, 'N-5678') == 'Книга: Война и мир\nАвтор: Лев Толстой'
    assert get_shelf(directories, 'N-5678') == shelf
    assert len(books) == 4
    assert directories[shelf].count('N-5678') == 1


@pytest.mark.parametrize('number', ['P-1234', 'F-88006', 'D-1122'])
def test_add_existing_book(books_and_shelves, number):
    books, directories = books_and_shelves
    before_books = [book.copy() for book in books]
    before_directories = {shelf: numbers.copy() for shelf, numbers in directories.items()}

    result = add_book(books, directories, number, 'Другая книга', 'Другой автор', '3')

    assert result == 'Такая книга уже есть в списке'
    assert books == before_books
    assert directories == before_directories
