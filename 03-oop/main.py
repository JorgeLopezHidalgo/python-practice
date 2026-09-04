class Libro:
    def __init__(self, titulo, autor, isbn, available):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.available = available

    def __str__(self):
        return f"Libro: {self.titulo}, Autor: {self.autor}, ISBN: {self.isbn}, Disponible: {self.available}"

    def prestar(self):
        if self.available:
            self.available = False
        return f"{self.titulo} ha sido prestado."

    def devuelto(self):
        if self.available:
            self.available = True
        return f"{self.titulo} ha sido devuelto."


book_1 = Libro(
    "100 años de soledad", "Gabriel Garcia Marquez", "978-0-307-47452-8", True
)
book_2 = Libro(
    "El amor en los tiempos del colera",
    "Gabriel Garcia Marquez",
    "978-0-307-47453-5",
    False,
)
book_3 = Libro(
    "Cien años de soledad", "Gabriel Garcia Marquez", "978-0-307-47454-2", True
)
book_4 = Libro(
    "El amor en los tiempos del colera",
    "Gabriel Garcia Marquez",
    "978-0-307-47455-9",
    False,
)
