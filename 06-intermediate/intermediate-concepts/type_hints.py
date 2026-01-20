"""Typing con python"""

variable = 42  # Entero
print(f"Variable: {variable}, del tipo: {type(variable)}")

variable = "Texto de prueba"  # Entero
print(f"Variable: {variable}, del tipo: {type(variable)}")

# Variable = valor
# variable : tipo = valor
# Anotacion de tipo (type hint)
otra_variable: int = 44
print(f"Variable: {variable}, del tipo: {type(variable)}")

# Python no fuerza el tipo en tiempo de ejecución
otra_varialbe = "texto"  # Un validodador de tipos marcará incompatibilidad

user_id: int | None = None


def suma_clase(a: int, b: int) -> int:
    return a + b


articles: list[dict] = [
    {"title": "Example"},
    {"title": "Example 2"},
]
articles_dos: list[list[str]] = [["articulos", "otros", 123], ["articulos", "otros"]]

from typing import Any
"""Cuando migras código sin tipado, 
any permite avanzar mientras decides los tipos reales. Úsalo con moderación para no perder los beneficios del tipado.


any acepta cualquier tipo de dato.
Útil al mover un proyecto sin typing a código tipado.
No sobreabusar: mejor sin tipado que llenarlo de any en todos los archivos.
Instala la extensión MyPy para detectar errores y empezar a limpiar el código mientras construyes el proyecto.

"""

articles_tres: list[list[Any]] = [["articulos", "otros", 123], ["articulos", "otros"]]

# int, str, list, dict, tuple, Any
# Any nos permite validar cualquier tipo de dato

