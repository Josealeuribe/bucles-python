animales = ['pez','gato','loro','cocodrilo']
numeros = [52,16,14,72]

# Recorriendo la lista animales
for animal in animales:
    print(f'Ahora la variable animal es igual a: {animal}')

# Recorriendo la lista numeros y multiplicando por 10
for numero in numeros:
    resultado = numero * 10
    print(resultado)

# Iterando dos listas del mismo tammaño a el mismo tiempo    
for numero,animal in zip(animales,numeros):
    print(f'recorriendo lista 1: {numero}')
    print(f'recorriendo lista 2: {animal}')

# Iterando valores hasta un punto dado
for num in range(5,56):
    print(num)
    
# Forma no optima de recorrer una lista con su indice (no funciona en conjuntos)
for num in range(len(numeros)):
    print(numeros[num])
    
# Forma correcta de recorrer una lista con su indice
for num in enumerate(numeros):
    indice = num[0]
    valor = num[1]
    print (f'El indice es: {indice} y valor es: {valor}')
    
# Usando el for/else
for numero in numeros:
    print(f'Ejecutando el ultimo buvle, valor actual: {numero}')
else:
    print('El bucle termino')
    
# Funciona exactamente igual para tuplas como para conjuntos