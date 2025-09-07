
num = input("Ingresa un número entero: ")

contador = 0
for _ in num:  # Recorre cada carácter
    if _.isdigit() or (_ == '-' and contador == 0):  # Ignora el signo
        if _.isdigit():
            contador += 1

print(f"El número tiene {contador} dígitos.")
