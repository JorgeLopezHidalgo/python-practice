# name = "Ana"
# year = 2020
# text = f"Hola {name}"
# text_2 = "Hola"


# text_calculado = f"Hola, {name}, tu edad es: {2025 - year} años"
# print(text_calculado)

# text_func = f"Hola {name.upper()}"
# print(text_func)

# edad = 20
# text_if = f"Hola {name}, eres {'mayor' if edad >= 18 else 'menor'} de edad"
# print(text_if)

# price = 49.99
# quantity = 3
# print(f"Total cost: ${price * quantity:.2f}")  # Calculations right in the string!


# bank_balance = 1200000000
# text = f"Tu saldo en la cuenta bancaria es: {bank_balance:,}"
# print(text)


# stock_price = 1.405
# text = f"El valor del stock price es: {stock_price:.2f}"  # Solo toma un valor decimal
# print(text)

user_id = 1
text = f"Su id es: {user_id:04d}"  # Podemos agregar las cantidades de 0 que queramos
# print(text)

product = "Laptop"
price = 1000

text = f"Producto: {product:>15} | Precio: {price:>10}"
# print(f"{text}\n{text}")

from datetime import datetime

date = datetime(2024, 12, 5, 10, 10)
text = f"La fecha completa es {date: %A %d de %B de %Y a las %I:%M %p}"
print(text)

porcentage = 0.2
print(f"el porcentaje es: {porcentage:0.2%}")
masa_espacio = 150000000000000000000000000000000000000000000000000000000
print(
    f"Se estima que la materia oscura constituye el {0.27:0.2%} del contenido total del universo, aportando una masa aproximada de {masa_espacio:0.1e} kg en el universo observable."
)
