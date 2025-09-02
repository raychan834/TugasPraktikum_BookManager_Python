class Book:
    def __init__(self, title, author, year):
        # Validasi input
        if not title or not title.strip():
            raise ValueError("Judul tidak boleh kosong")
        if not author or not author.strip():
            raise ValueError("Penulis tidak boleh kosong")
        if year <= 0:
            raise ValueError("Tahun harus lebih besar dari 0")

        self.title = title
        self.author = author
        self.year = year

    def __eq__(self, other):
        return isinstance(other, Book) and \
               self.title.lower() == other.title.lower() and \
               self.author.lower() == other.author.lower() and \
               self.year == other.year

    def __repr__(self):
        return f"{self.title} - {self.author} ({self.year})"
