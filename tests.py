import pytest

from main import BooksCollector


class TestBooksCollector:

    # --- add_new_book ---

    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.get_books_genre()) == 2

    def test_add_new_book_has_no_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Мастер и Маргарита')
        assert collector.get_books_genre() == {'Мастер и Маргарита': ''}

    @pytest.mark.parametrize('name', ['', 'К' * 41])
    def test_add_new_book_invalid_name_not_added(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert collector.get_books_genre() == {}

    def test_add_new_book_duplicate_added_once(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Дюна')
        assert len(collector.get_books_genre()) == 1

    # --- set_book_genre ---

    def test_set_book_genre_valid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        assert collector.get_book_genre('Дюна') == 'Фантастика'

    def test_set_book_genre_unknown_genre_not_set(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Роман')
        assert collector.get_book_genre('Дюна') == ''

    # --- get_book_genre ---

    def test_get_book_genre_returns_genre_by_name(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        assert collector.get_book_genre('Оно') == 'Ужасы'

    # --- get_books_with_specific_genre ---

    @pytest.mark.parametrize('genre, expected', [
        ['Фантастика', ['Дюна', 'Автостопом по галактике']],
        ['Комедии', ['Ревизор']],
        ['Детективы', []],
    ])
    def test_get_books_with_specific_genre(self, genre, expected):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        collector.add_new_book('Автостопом по галактике')
        collector.set_book_genre('Автостопом по галактике', 'Фантастика')
        collector.add_new_book('Ревизор')
        collector.set_book_genre('Ревизор', 'Комедии')
        assert collector.get_books_with_specific_genre(genre) == expected

    # --- get_books_genre ---

    def test_get_books_genre_returns_current_dict(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        assert collector.get_books_genre() == {'Дюна': 'Фантастика'}

    # --- get_books_for_children ---

    @pytest.mark.parametrize('genre, expected', [
        ['Мультфильмы', True],
        ['Ужасы', False],
        ['Детективы', False],
    ])
    def test_get_books_for_children_age_rating_excluded(self, genre, expected):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', genre)
        assert ('Книга' in collector.get_books_for_children()) == expected

    # --- add_book_in_favorites ---

    def test_add_book_in_favorites_added(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert collector.get_list_of_favorites_books() == ['Дюна']

    def test_add_book_in_favorites_duplicate_not_added(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert collector.get_list_of_favorites_books() == ['Дюна']

    # --- delete_book_from_favorites ---

    def test_delete_book_from_favorites_removed(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        collector.delete_book_from_favorites('Дюна')
        assert collector.get_list_of_favorites_books() == []

    # --- get_list_of_favorites_books ---

    def test_get_list_of_favorites_books_returns_list(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Ревизор')
        collector.add_book_in_favorites('Дюна')
        collector.add_book_in_favorites('Ревизор')
        assert collector.get_list_of_favorites_books() == ['Дюна', 'Ревизор']