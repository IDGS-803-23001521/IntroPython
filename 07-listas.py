lista1=["Dario",33,9.5,True,"German",20.8]
print(lista1) #imprime completo
print(lista1[:]) #imprime completo
print(lista1[2]) #imprime el que esta en esa posición
print(lista1[-1]) #imprime imprime de derecha a izquierda
print(lista1[0:3]) #imprime de donde se indica hasta la posición que se indica
print(lista1[3:]) #imprime los ultimos elementos


lista1.append("Pedro") # agrega al final
print(lista1)
lista1.insert(2,"Ana") # indicar donde insertar 
print(lista1)
lista1.extend(["uno",1.1,False]) # inserta cadena de caracteres
print(lista1)
lista1.remove(33) # remueve el valor que da
print(lista1)
lista1.pop() # elimina el ultimo
print(lista1)
print("")
print("")
lista2=["tres","cuatro"]
lista3=lista1+lista2
print(lista3)
print("")
print("")
print(lista2*4) # la multiplica
lista4=[2,1,5,4,3]
print(lista4)
lista4.sort() # ordena la lista
print(lista4)
