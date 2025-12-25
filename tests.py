from main import BooksCollector
import pytest


class TestBooksCollector:

    @pytest.fixture
    def collector(self):
        return BooksCollector()

    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        assert len(collector.get_books_rating()) == 2

    @pytest.mark.parametrize("name,genre", ["Властелин колец", "Фантастика"], 
                                                   ["Шерлок Холмс", "Детективы"],
                                                   ["Оно", "Ужасы"])
    def test_set_book_genre_exist(self, collector, name, genre):
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)

        assert collector.books_genre[name] == genre

    @pytest.mark.parametrize("name,genre", ["Граф Монте-Кристо", "Роман"], 
                                                   ["Стихи о советском паспорте", "Поэзия"],
                                                   ["Лучшая книга", None])
    def test_set_book_genre_not_exist(self, collector, name, genre):
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)

        assert collector.books_genre[name] == ""

    @pytest.mark.parametrize("name,genre", ["Властелин колец", "Фантастика"], 
                                                   ["Шерлок Холмс", "Детективы"],
                                                   ["Оно", "Ужасы"])
    def test_get_book_genre_name_genre_exist(self, collector, name, genre):
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)

        assert collector.get_book_genre(name) == genre

    @pytest.mark.parametrize("name,genre", ["Граф Монте-Кристо", "Роман"], 
                                                   ["Стихи о советском паспорте", "Поэзия"],
                                                   ["Лучшая книга", None])
    def test_get_book_genre_not_exist(self, collector, name, genre):
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)

        assert collector.get_book_genre(name) == None

    def test_get_books_with_specific_genre_books_valid(self, collector):
        collector.books_genre = {"Властелин колец": "Фантастика", 
                                 "Шерлок Холмс": "Детективы",
                                 "Трудно быть Богом": "Фантастика",
                                 "Мёртвые души": "Комедии",
                                 "Горе от ума": "Комедии"}
        specific_genre = "Фантастика"
        exp_res = ["Властелин колец", "Трудно быть Богом"]

        assert collector.get_books_with_specific_genre(specific_genre) == exp_res

    def test_get_books_genre_books_correct_dict(self, collector):
        collector.books_genre = {"Властелин колец": "Фантастика", 
                                 "Шерлок Холмс": "Детективы",
                                 "Трудно быть Богом": "Фантастика",
                                 "Мёртвые души": "Комедии",
                                 "Горе от ума": "Комедии"}
        exp_res = collector.books_genre

        assert collector.get_books_genre() == exp_res

    def test_get_books_for_children_these_books_in_collection(self, collector):
        collector.books_genre = {"Властелин колец": "Фантастика", 
                                 "Шерлок Холмс": "Детективы",
                                 "Трудно быть Богом": "Фантастика",
                                 "Оно": "Ужасы",
                                 "Горе от ума": "Комедии"}
        exp_res = ["Властелин колец", "Трудно быть Богом", "Горе от ума"]

        assert collector.get_books_for_children() == exp_res

    def test_get_books_for_children_these_books_not_in_collection(self, collector):
        collector.books_genre = { "Шерлок Холмс": "Детективы",
                                 "Оно": "Ужасы",
                                 "Убийство в Восточном экспрессе": "Ужасы"}
        
        assert collector.get_books_for_children() == []

    def test_add_book_in_favorites_name_not_in_favorites(self, collector):
        collector.books_genre = {"Властелин колец": "Фантастика", 
                                 "Шерлок Холмс": "Детективы",
                                 "Трудно быть Богом": "Фантастика",
                                 "Оно": "Ужасы",
                                 "Горе от ума": "Комедии"}
        name = "Шерлок Холмс"
        collector.favorites = ["Властелин колец"]
        collector.add_book_in_favorites(name)

        assert collector.favorites == ["Властелин колец", "Шерлок Холмс"]

    def test_add_book_in_favorites_name_already_in_favorites(self, collector):
        collector.books_genre = {"Властелин колец": "Фантастика", 
                                 "Шерлок Холмс": "Детективы",
                                 "Трудно быть Богом": "Фантастика",
                                 "Оно": "Ужасы",
                                 "Горе от ума": "Комедии"}
        name = "Шерлок Холмс"
        collector.favorites = ["Властелин колец", "Шерлок Холмс"]
        collector.add_book_in_favorites(name)

        assert collector.favorites == ["Властелин колец", "Шерлок Холмс"]

    def test_delete_book_from_favorites_name_in(self, collector):
        collector.favorites = ["Властелин колец", "Шерлок Холмс"]
        collector.delete_book_from_favorites("Шерлок Холмс")

        assert collector.favorites == ["Шерлок Холмс"]

    def test_get_list_of_favorites_books_full_list(self, collector):
        collector.favorites = ["Властелин колец", "Шерлок Холмс"]
        exp_res = ["Властелин колец", "Шерлок Холмс"]
        
        assert collector.get_list_of_favorites_books == exp_res