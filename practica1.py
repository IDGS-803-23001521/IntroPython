num1 = int(input("Ingresa el primer número: "))
num2 = int(input("Ingresa el segundo número: "))

contador = 0
resultado = 0
operacion = ""

while contador < num2:
    resultado += num1
    operacion += str(num1)
    if contador < num2 - 1:
        operacion += " + "
    contador += 1

print(operacion, "=", resultado)
