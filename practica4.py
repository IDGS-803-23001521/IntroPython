#pedir 20 numero, repetidos y sin repetrir 
#los lamecene en una lista, muestre una lista de mayor a menor, nos diga cual son los repetidos y cuantas veces se repitieron 
#y lista de pares e impares

#ejemplo
#1 1 1 2 2 2 3 3 3 4 4 4 5 6 7 8 9 0 10 11

#1-3
#2-3
#3-3
#4-4

#pares:[2,4,6,8,10]
#inpares:[1,3,5,7,9,11]

into=0
lista=[]
while into<20:
    num=int(input("Por favor, ingrese 20 numeros, entre ellos repetidos y no repetidos: "))
    lista.append(num)
    print(lista)
    into+=1

lista.sort()
print()
print(lista)

repetidos = {}
for num in lista:
    if lista.count(num) > 1:
        repetidos[num] = lista.count(num)

print("")
print("Números repetidos y sus repeticiones:")
for num in repetidos:
    print(num, "-", repetidos[num])

pares = []
impares = []

for num in lista:
    if num % 2 == 0:
        if num not in pares:
            pares.append(num)
    else:
        if num not in impares: 
            impares.append(num)

pares.sort()
impares.sort()

print("Números pares:", pares)
print("Números impares:", impares)