# qa_python
## collector
Фикстура создаёт объект класса
## test_add_new_book_add_two_books
Существовал изначально, проверяет добавились ли книги
## test_set_book_genre_exist
Параметризованный тест, проверяет установился ли жанр, при этом жанр существует в списке genre
## test_set_book_genre_not_exist
То же самое, но жанра нет в списке
## test_get_book_genre_name_genre_exist
Параметризованный тест, проверяет верный ли жанр установился; жанр есть в списке genre
## test_get_book_genre_not_exist
То же самое, но жанр не в списке
## test_get_books_with_specific_genre_books_valid
Проверяет правильный отбор фильмов с определенным жанром
## test_get_books_genre_books_correct_dict
Сравнивает изначальный словарь и полученный через метод
## test_get_books_for_children_these_books_in_collection
Сравнивает ожидаемый список книг, разрешённых для детей, и полученный список через метод; разрешённые книги есть в списке
## test_get_books_for_children_these_books_not_in_collection
То же самое, но подобных книг нет в списке
## test_add_book_in_favorites_name_not_in_favorites
Говорит добавились ли книги в список избранных; при этом изначально этой книги нет в данном списке
## test_add_book_in_favorites_name_already_in_favorites
То же самое, но такая книга уже есть в списке
## test_delete_book_from_favorites_name_in
Проверяет удалилась ли книга из избранного
## test_get_list_of_favorites_books_full_list
Проверяет равен ли список избранных и список, полученный из соответсвующего метода