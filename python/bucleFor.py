# Ejercicios con bucles for

# 1. Imprimir números pares del 2 al 20
print("Ejercicio 1:")
for i in range(2, 21, 2):
    print(i)

# 2. Tabla de multiplicar de un número
print("\nEjercicio 2:")
num = int(input("Ingresa un número: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# 3. Suma de números pares desde 1 hasta n
print("\nEjercicio 3:")
n = int(input("Ingresa un número entero positivo: "))
suma = 0
for i in range(2, n + 1, 2):
    suma += i
print("La suma de los pares es:", suma)

# 4. Calcular factorial
print("\nEjercicio 4:")
num = int(input("Ingresa un número para calcular su factorial: "))
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print("El factorial es:", factorial)

# 5. Serie de números primos del 1 al 50
print("\nEjercicio 5:")
for num in range(2, 51):
    es_primo = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            es_primo = False
            break
    if es_primo:
        print(num)

# 6. Serie 1, 3, 6, 10, 15, ..., n
print("\nEjercicio 6:")
n = int(input("Ingresa un número para la serie: "))
suma = 0
for i in range(1, n + 1):
    suma += i
    print(suma)

# 7. Primeros 10 términos de Fibonacci
print("\nEjercicio 7:")
a, b = 0, 1
for _ in range(10):
    print(a)
    a, b = b, a + b

# 8. Suma de los primeros 100 números naturales
print("\nEjercicio 8:")
suma = 0
for i in range(1, 101):
    suma += i
print("La suma es:", suma)

# 9. Divisores de un número
print("\nEjercicio 9:")
num = int(input("Ingresa un número: "))
for i in range(1, num + 1):
    if num % i == 0:
        print(i)

# 10. Primeros 10 números primos
print("\nEjercicio 10:")
contador = 0
num = 2
while contador < 10:
    es_primo = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            es_primo = False
            break
    if es_primo:
        print(num)
        contador += 1
    num += 1
