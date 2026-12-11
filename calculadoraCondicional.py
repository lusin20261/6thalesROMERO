print("=============================================")
print("         Mi calculadora")
print("=============================================")

while true:
    print("")
    print("¿Que operacion deseas realizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Radicacion")
    print("7. Salir")
    print("---------------------------------------------")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        num1 = input("Ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero: ")
        num2 = int(num2)
        print("El resultado de la suma es :",num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer numero: ")
        num1 = input(num1)
        num2 = int("Ingresa el segundo numero: ")
