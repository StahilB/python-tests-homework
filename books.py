def get_book(books, book_number):
    for book in books:
        if book['number'] == book_number:
            return f"Книга: {book['title']}\nАвтор: {book['author']}"
    return 'Книга не найдена в базе'


def get_shelf(directories, book_number):
    for shelf_number, numbers in directories.items():
        if book_number in numbers:
            return shelf_number
    return 'Полки с такой книгой не найдено'


def add_book(books, directories, book_number, book_title, book_author, shelf_number):
    for numbers in directories.values():
        if book_number in numbers:
            return 'Такая книга уже есть в списке'

    new_book = {
        'number': book_number,
        'title': book_title,
        'author': book_author,
    }
    books.append(new_book)

    if shelf_number in directories:
        directories[shelf_number].append(book_number)
    else:
        directories[shelf_number] = [book_number]

    return f'Книга добавлена на полку: {shelf_number}'


if __name__ == '__main__':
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

    print(get_book(books, 'P-1234'))
    print(get_shelf(directories, 'D-1122'))
    print(get_book(books, '12345'))
    print(add_book(books, directories, 'P-1234', 'Евгений Онегин', 'Александр Пушкин', '3'))
    print(add_book(books, directories, 'N-5678', 'Война и мир', 'Лев Толстой', '3'))
    print(get_shelf(directories, 'N-5678'))
    print(get_book(books, 'N-5678'))
    print(get_shelf(directories, '12345'))
