num = int(input("Ingresa un número: "))

if num <= 1:
    print("No es primo.")
else:
    es_primo = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            es_primo = False
            break

    if es_primo:
        print("El número es primo.")
    else:
        print("El número NO es primo.")
