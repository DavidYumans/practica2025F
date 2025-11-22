# Ejercicios con bucles while

# 1. Imprimir números del 1 al 20
print("Ejercicio 1:")
i = 1
while i <= 20:
    print(i)
    i += 1

# 2. Imprimir números desde 1 hasta un número dado
print("\nEjercicio 2:")
num = int(input("Ingresa un número: "))
i = 1
while i <= num:
    print(i)
    i += 1

# 3. Sumar números positivos hasta que se ingrese uno negativo
print("\nEjercicio 3:")
suma = 0
num = float(input("Ingresa un número positivo (negativo para detener): "))
while num >= 0:
    suma += num
    num = float(input("Ingresa otro número: "))
print("La suma total es:", suma)

# 4. Secuencia de Fibonacci hasta un número ingresado
print("\nEjercicio 4:")
limite = int(input("Ingresa el límite para Fibonacci: "))
a, b = 0, 1
while a <= limite:
    print(a)
    a, b = b, a + b

# 5. Ingresar números hasta que la suma sea mayor a 100
print("\nEjercicio 5:")
suma = 0
while suma <= 100:
    num = float(input("Ingresa un número: "))
    suma += num
print("La suma final es:", suma)

# 6. Imprimir números pares hasta un número dado
print("\nEjercicio 6:")
num = int(input("Ingresa un número: "))
i = 2
while i <= num:
    print(i)
    i += 2

# 7. Calcular la media de números ingresados
print("\nEjercicio 7:")
total = 0
contador = 0
num = float(input("Ingresa un número (0 para terminar): "))
while num != 0:
    total += num
    contador += 1
    num = float(input("Ingresa otro número: "))
if contador > 0:
    print("La media es:", total / contador)
else:
    print("No se ingresaron números.")

# 8. Ingresar números hasta que sea 0
print("\nEjercicio 8:")
num = float(input("Ingresa un número (0 para detener): "))
while num != 0:
    num = float(input("Ingresa otro número: "))
print("Programa finalizado.")

# 9. Imprimir primeros 10 números naturales y su cuadrado
print("\nEjercicio 9:")
i = 1
while i <= 10:
    print(i, "-", i**2)
    i += 1

# 10. Producto de los primeros 10 números naturales
print("\nEjercicio 10:")
producto = 1
i = 1
while i <= 10:
    producto *= i
    i += 1
print("El producto es:", producto)
