a = float(input("Ingresa el primer número: "))
b = float(input("Ingresa el segundo número: "))
c = float(input("Ingresa el tercer número: "))

if a >= b and a >= c:
    print("El mayor es:", a)
elif b >= a and b >= c:
    print("El mayor es:", b)
else:
    print("El mayor es:", c)
