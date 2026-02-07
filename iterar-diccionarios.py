diccionario = {
    'nombre': 'Lucas',
    'apellido': 'Dalto',
    'subs': 1000000
    }

# Recorriendo diccioanrio para obtener las clavaes
for key in diccionario:
    key
    print(f'La clave es: {key}')

# Recorriendo diccionario con items() para obtener la clave y el valor
for datos in diccionario.items():
    key = datos [0]
    value = datos[1]
    print(f'La clave es: {key} y el valor es: {value}')