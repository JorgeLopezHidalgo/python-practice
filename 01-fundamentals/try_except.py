try:
    numero = 10/0 

except ZeroDivisionError: 
    print("No se puede dividir entre 0")

x=1
try:
    print(x)

except NameError:
    print("Esta variable no ha sido definida")
finally:
    print("esto sera ejecutado siendo exitoso o no")

