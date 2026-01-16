texto='desarrollo web profesional utl'

print(texto) # imprime tal cual
print(texto.lower()) # convierte a minusculas
print(texto.upper()) # convierte a mayusculas
print(texto.title()) # Tipo titulos, la primera de cada palabra mayusculas
print(texto.find("al")) # en que posición esta el "al"
print(texto.count("e")) # cuantas e tiene la oración 

print(texto.replace("e","a")) # remplaza la primera por la segunda

cadenaSeparada=texto.split(" ") # genera una lista cada uqe encuentra un espacio
print(cadenaSeparada)

print(type(cadenaSeparada))
