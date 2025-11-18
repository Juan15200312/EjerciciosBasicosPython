"""
1. Realiza un programa de cambio de divisas euro-latam. Almacenaremos en una tabla los cambios respecto al euro.
La idea es que una vez el usuario introduzca una cantidad de euros y la moneda a la que quiere cambiar,
y le devuelva la cantidad cambiada.

Bolívar Venezolano - 202,78
Guaraní Paraguayo - 8.336,03
Peso Argentino - 1.564,31
Peso Boliviano - 8,0736
Peso Chileno - 1.120,74
Peso Colombiano - 4.562,79
Peso Uruguayo - 46,602
Real Brasileño - 6,2661
Sol Peruano - PEN - 4,0908
"""

divisas = [
    {'moneda': 'Bolívar Venezolano', 'valor': 202.78},
    {'moneda': 'Guaraní Paraguayo', 'valor': 8336.03},
    {'moneda': 'Peso Argentino', 'valor': 1564.31},
    {'moneda': 'Peso Boliviano', 'valor': 80736},
    {'moneda': 'Peso Chileno', 'valor': 1120.74},
    {'moneda': 'Peso Colombiano', 'valor': 4562.79},
    {'moneda': 'Peso Uruguayo', 'valor': 46602},
    {'moneda': 'Real Brasileño', 'valor': 62661},
    {'moneda': 'Sol Peruano', 'valor': 4.0908},
]


def printDivisas(divisas):
    for i in range(len(divisas)):
        print(f'{i}. {divisas[i]['moneda']} --> {divisas[i]['valor']}')

def cambio(opcion, divisas):
    try:
        dineroEuro = float(input('Ingrese la cantidad de euros (€) que desea cambiar (ej: 150.25): '))
        dineroCambio = dineroEuro*divisas[opcion]['valor']
        return f'✅ Su dinero se cambio correctamente: {dineroCambio} 💲'
    except Exception:
        return '❌ Ingrese una cantidad valida!'

def menu():
    continuar = True
    while continuar:
        print('1. Realziar un cambio EURO - LATAM')
        print('2. Salir')
        opcion = input('Ingrese una opcion: ')
        if opcion == '1':
            printDivisas(divisas)
            try:
                opcion = int(input('💸 Seleccione a que tipo de moneda desea cambiar: '))
                print(cambio(opcion, divisas)) if (0 <= opcion < 9) else print('Ingrese una opcion valida!')
            except ValueError:
                print('❌ Ingrese una opcion del menu!')
        elif opcion == '2':
            print('✋🏻 Hasta pronto')
            continuar = False
        else:
            print('⚠️ Ingrese una opcion valida!')

menu()
