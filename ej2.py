# 💥🧨💣💀💎✨💯💰🏆
import random

def pintarMapa(mapa):
    for fila in mapa:
        print(" ".join(map(str, fila)))

def crearMapa():
    mapa = [
        ["5 |", " ", " ", " ", " ", " "],
        ["4 |", " ", " ", " ", " ", " "],
        ["3 |", " ", " ", " ", " ", " "],
        ["2 |", " ", " ", " ", " ", " "],
        ["1 |", " ", " ", " ", " ", " "],
        ["   ", "_", "_", "_", "_", "_"],
        ["   ", "1", "2", "3", "4", "5"],
    ]
    return mapa

def jugar():
    mapa = crearMapa()
    XYMina = [random.randint(1, 5), random.randint(1, 5)]
    XYTesoro = [random.randint(1, 5), random.randint(1, 5)]

    while XYMina == XYTesoro:
        XYTesoro = [random.randint(1, 5), random.randint(1, 5)]

    print(f'Cordenadas Mina: X: {XYMina[0]} / Y: {XYMina[1]}')
    print(f'Cordenadas Tesoro: X: {XYTesoro[0]} / Y: {XYTesoro[1]}')

    filaMina = 5 - XYMina[1]
    columnaMina = XYMina[0]

    coninuar = True
    while coninuar:
        pintarMapa(mapa)
        try:
            x = int(input('Ingrese la coredenada X: '))
            y = int(input('Ingrese la coredenada Y: '))

            fila = 5 - y
            columna = x

            if not (0<x<6 and 0<y<6):
                print('❌ Ingresa unas coordenadas validas, x: 1-5 / y: 1-5')
            elif XYMina[0] == x and XYMina[1] == y:
                coninuar = False
                mapa[fila][columna] = '💀'
                pintarMapa(mapa)
                print('Pisaste la mina 💥💣, perdiste el juego 💀')
            elif XYTesoro[0] == x and XYTesoro[1] == y:
                coninuar = False
                mapa[fila][columna] = '💎'
                mapa[filaMina][columnaMina] = '💣'
                pintarMapa(mapa)
                print('Felicidades 🎉 Ganaste el juego 🏆')
                print('El tesoro se encontraba ahi --> 💣')
            else:
                mapa[fila][columna] = 'X'
                if (x+1 == XYMina[0] and y == XYMina[1]) or (x == XYMina[0] and y+1 == XYMina[1]) or (x-1 == XYMina[0] and y == XYMina[1])or (x == XYMina[0] and y-1 == XYMina[1]):
                    print('⚠️ Cuidaddo! Tienes la mina cerca 💣')
                else:
                    print('❌ Ahi no esta el tesoro 💎!')

        except ValueError:
            print('❌ Ingresa unas coordenadas validas, x: 1-5 / y: 1-5')

def menu():
    continuar = True
    while continuar:
        print('1. Empezar el juego')
        print('2. Salir')
        opcion = input('Ingrese una opcion: ')
        if opcion == '1':
            jugar()
        elif opcion == '2':
            print('✋🏻 Hasta pronto')
            continuar = False
        else:
            print('⚠️ Ingrese una opcion valida!')


menu()
