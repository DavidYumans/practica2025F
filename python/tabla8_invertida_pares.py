# Programa que muestra la tabla del 8 invertida, solo números pares

for i in range(10, 0, -1):
    resultado = 8 * i
    if resultado % 2 == 0:
        print(f"8 x {i} = {resultado}")
