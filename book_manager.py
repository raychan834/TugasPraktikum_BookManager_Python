class BookManager:
    def __init__(self):
        self.books = []

    # Tambah buku baru
    def add_book(self, book):
        if not book:
            return False
        if self.is_book_exists(book.title):
            return False
        self.books.append(book)
        return True

    # Ambil semua buku
    def get_all_books(self):
        return list(self.books)

    # Hapus buku berdasarkan judul
    def remove_book(self, title):
        if not title or not title.strip():
            return False
        for b in self.books:
            if b.title.lower() == title.lower():
                self.books.remove(b)
                return True
        return False

    # Cari buku berdasarkan author
    def find_books_by_author(self, author):
        return [b for b in self.books if b.author.lower() == author.lower()]

    # Jumlah buku
    def get_book_count(self):
        return len(self.books)

    # Cek apakah buku sudah ada
    def is_book_exists(self, title):
        return any(b.title.lower() == title.lower() for b in self.books)

    # Kosongkan koleksi
    def clear_books(self):
        self.books.clear()
