# Creando las listas
frutas = ['banano','manzana','ciruela','pera','naranja','granada','durazno']
cadena = 'Hola dalto'
numeros = [2,5,8,10]

# Evitando que se coma una manzana con la sentencia continue
for fruta in frutas:
    if fruta == 'manzana':
        continue
    print(f'Me voy a comer una {fruta}') 
    
# Evitando que el bucle siga ejecutandose
for fruta in frutas:
    print(f'Me voy a comer una {fruta}')
    if fruta == 'pera':
        break
print('Bucle terminado')
    
# Recorrer una cadena de texto
for letra in cadena:
    print(letra)

# For en una sola linea de cofigo (Duplicamos los numeros)
numeros_duplicados = [x*2 for x in numeros]
print(numeros_duplicados) 
