x=5
y=3
z = 10



if x>y and x>z:
    print("z es mayor a y y x es mayor a z")
elif x==y:
    print("x es igual a y")
else:
    print("ninguna de las condiciones anteriores se cumple")




a = "Python"
b = "Javascript"
c = "Python"

if a==c:
    if a == b:
        print("a es igual a c pero es disdinto a b")
    else:
        print("Estoy saliendo por el else del IF interno")
else: 
    print("a no es igual a b")

e=10 
f = 10

if e == f: 
    pass  # No hace nada y continua con el codigo; Para ignorar la estructura if hasta tanto definamos que comportamiento se espera

