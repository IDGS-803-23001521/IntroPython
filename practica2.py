import os

def sumar():
    print("")
    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))
    suma=int(num1)+int(num2)
    print("La suma de '{} + {}' es igual a: {} ✨".format(num1,num2,suma))
    volver()


def restar():
    print("")
    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))
    resta=int(num1)-int(num2)
    print("La resta de '{} - {}' es igual a: {} ✨".format(num1,num2,resta))
    volver()

def multiplicar():
    print("")
    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))
    multi=int(num1)*int(num2)
    print("La multiplicación de '{} * {}' es igual a: {} ✨".format(num1,num2,multi))
    volver()

def dividir():
    print("")
    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))
    if num2 == 0:
        print("No se puede dividir entre 0")
        volver()
    else:
        div=int(num1)/int(num2)
        print("La división de '{} / {}' es igual a: {} ✨".format(num1,num2,div))
        volver()

def salir():
    print("Fin del programa, ¡¡hasta luego ✨✨✨ !!")

def menu():
    print(" ")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    print(" ")

def volver():
    print(" ")
    volver = input("¿Deseas realizar otra operación?  (s/n) ")
    if volver == "s" or volver == "S":
        main()
    else:
        salir()

def main():
    print(" ")
    print("! HOLA, BIENVENIDO PROFE :) !")
    menu()
    option = input("¿Qué desea realizar 👀? ")

    if  option=="1":
        sumar()
    elif  option=="2":
        restar()
    elif  option=="3":
        multiplicar()
    elif  option=="4":
        dividir()
    else: 
        salir()

if __name__ == "__main__":
    main()