'''
pedir al usuario que ingrese 20 numeros repetidos y sin repetir los almacene en una lista y luego los muestre la lista ordena de menor a mayor,
tambien nos diga cuantos son repetidos y cuantas veces se repitieron separarlos entre e impares
'''
todos_los_numeros = []

print("Por favor, ingresa 20 números:")
for i in range(20):
    num = int(input(f"Ingresa el número {i+1}: "))
    todos_los_numeros.append(num)

lista_ordenada = []
pares = []
impares = []
reporte_repetidos = []

todos_los_numeros.sort()

for numero in todos_los_numeros:

    if numero not in lista_ordenada:
        lista_ordenada.append(numero)
        
        if numero % 2 == 0:
            pares.append(numero)
        else:
            impares.append(numero)

        veces = todos_los_numeros.count(numero)
        if veces > 1:
            reporte_repetidos.append(f"El número {numero} se repitió {veces} veces.")


print("\n" + "="*40)
print("RESULTADOS")
print("="*40)

print(f"Lista ordenada (sin repetir): {lista_ordenada}")
print(f"Números Pares: {pares}")
print(f"Números Impares: {impares}")

print("\n--- Reporte de Repetidos ---")
if len(reporte_repetidos) > 0:
    print(f"Hay {len(reporte_repetidos)} números que se repitieron:")
    for reporte in reporte_repetidos:
        print(reporte)
else:
    print("No hubo números repetidos.")