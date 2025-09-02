import unittest
from book import Book
from book_manager import BookManager

class TestBookManager(unittest.TestCase):
    def setUp(self):
        self.book_manager = BookManager()

    def test_add_book(self):
        """Test menambahkan buku"""
        book = Book("Pemrograman", "Andi", 2020)
        self.book_manager.add_book(book)
        self.assertEqual(1, self.book_manager.get_book_count())

    def test_remove_existing_book(self):
        """Test menghapus buku yang ada"""
        book = Book("Basis Data", "ErLangga", 2021)
        self.book_manager.add_book(book)

        removed = self.book_manager.remove_book("Basis Data")
        self.assertTrue(removed)
        self.assertEqual(0, self.book_manager.get_book_count())

    def test_remove_non_existing_book(self):
        """Test menghapus buku yang tidak ada"""
        book = Book("Java", "Budi", 2022)
        self.book.add_book(book)

        removed = self.book_manager.remove_book("Python")
        self.assertFalse(removed)
        self.assertEqual(1, self.book_manager.get_book_count())

    def test_find_books_by_author(self):
        """Test mencari buku berdasarkan author"""
        self.book_manager.add_book(Book("Java", "Budi", 2022))
        self.book_manager.add_book(Book("Python", "Andi", 2021))
        self.book_manager.add_book(Book("C++", "Budi", 2020))

        result = self.book_manager.find_books_by_author("Budi")
        self.assertEqual(2, len(result))

    def test_get_all_books(self):
        """Test mendapatkan semua buku"""
        self.book_manager.add_book(Book("Java", "Budi", 2022))
        self.book_manager.add_book(Book("Python", "Andi", 2021))

        all_books = self.book_manager.get_all_books()
        self.assertEqual(2, len(all_books))

if __name__ == '__main__':
    unittest.main()
