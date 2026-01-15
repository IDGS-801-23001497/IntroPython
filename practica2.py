'''
Crear un programa que tenga un menu con las siguientes opciones:
1 Suma 
2 Resta
3 Multiplicacion
4 Division
5 Salir
Cada opcion debe de ser una funcion diferente

'''
import os

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def division(a, b):
    return a / b


while True:
    print("--- MENU ---")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Salir")

    opc = input("opcion: ")

    if opc == '5':
        print("bye")
        break

    n1 = int(input("Numero 1: "))
    n2 = int(input("Numero 2: "))

    if opc == '1':
        print("Resultado:", sumar(n1, n2))
    elif opc == '2':
        print("Resultado:", restar(n1, n2))
    elif opc == '3':
        print("Resultado:", multiplicar(n1, n2))
    elif opc == '4':
        print("Resultado:", division(n1, n2))
        
    break
    