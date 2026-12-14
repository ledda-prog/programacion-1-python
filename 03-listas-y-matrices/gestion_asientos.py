aula = [['L','L','L','L'],
        ['L','L','L','L'],
        ['L','L','L','L']]

for fila in aula:
    for asiento in fila:
        print(asiento, end=' ')
    print('')
    
while True: # while a_ocupar != -1
    print('')
    fila_texto = input('Ingrese la fila a ocupar, (-1 para detener el programa): ').strip()
    while not (fila_texto.isdecimal() or fila_texto == '-1'):
        print('Ingrese un número entero, o -1 para salir.')
        fila_texto = input('Fila: ').strip()
    columna_texto = input('Ingrese la columna a ocupar, (-1 para detener el programa): ').strip()
    while not (columna_texto.isdecimal() or columna_texto == '-1'):
        print('Ingrese un número entero, o -1 para salir.')
        columna_texto = input('Columna: ').strip()
    a_ocupar_fila = int(fila_texto)
    a_ocupar_columna = int(columna_texto)
    
    if a_ocupar_fila in range(0,3) and a_ocupar_columna in range(0,4):
        if aula[a_ocupar_fila][a_ocupar_columna] == 'L':
            aula[a_ocupar_fila][a_ocupar_columna] = 'O'
            print('Lugar ocupado correctamente.')
            continue
        else:
            print('Ese lugar ya estaba ocupado.')
            continue
    
    if a_ocupar_fila == -1 or a_ocupar_columna == -1:
        print('Saliendo...')
        break
    
    print('Fila o columna fuera de rango. Fila debe ser un numero entre 0 y 2. Columna debe ser un numero entre 0 y 3.')
    
contador = 0
for fila in aula:
    contador += fila.count('O')

print(f'Hay {contador} asientos ocupados.')

for fila in aula:
    for asiento in fila:
        print(asiento, end=' ')
    print('')
