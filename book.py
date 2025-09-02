class Book:
    def __init__(self, title: str, author: str, year: int):
        if not title or not title.strip():
            raise ValueError("Judul tidak boleh kosong")
        if not author or not author.strip():
            raise ValueError("Penulis tidak boleh kosong")
        if not isinstance(year, int) or year < 1000 or year > 2100:
            raise ValueError("Tahun harus berupa angka antara 1000 - 2100")

        self.title = title.strip()
        self.author = author.strip()
        self.year = year

    def __repr__(self) -> str:
        return f"Book(title='{self.title}', author='{self.author}', year={self.year})"
