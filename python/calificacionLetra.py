nota = float(input("Ingresa la calificación (0-100): "))

if 90 <= nota <= 100:
    print("Calificación: A")
elif 80 <= nota <= 89:
    print("Calificación: B")
elif 70 <= nota <= 79:
    print("Calificación: C")
elif 60 <= nota <= 69:
    print("Calificación: D")
elif 0 <= nota < 60:
    print("Calificación: F")
else:
    print("Calificación fuera de rango.")
