"""
Módulo auxiliar para el juego de Blackjack/21
Contiene las funciones para manejar el mazo y las cartas
"""
import random

# Definición de las cartas del juego
CARTAS = [
    {'nombre': 'As', 'valor': 11},
    {'nombre': '2', 'valor': 2},
    {'nombre': '3', 'valor': 3},
    {'nombre': '4', 'valor': 4},
    {'nombre': '5', 'valor': 5},
    {'nombre': '6', 'valor': 6},
    {'nombre': '7', 'valor': 7},
    {'nombre': '8', 'valor': 8},
    {'nombre': '9', 'valor': 9},
    {'nombre': '10', 'valor': 10},
    {'nombre': 'J', 'valor': 10},
    {'nombre': 'Q', 'valor': 10},
    {'nombre': 'K', 'valor': 10}
]


def carta_aleatoria() -> dict:
    """Retorna una carta aleatoria del mazo"""
    return random.choice(CARTAS).copy()


def mano_nueva() -> dict:
    """Crea una nueva mano con dos cartas"""
    mano = {
        'tam': 2,
        'carta1': carta_aleatoria(),
        'carta2': carta_aleatoria()
    }
    return mano


def agregar_carta(mano: dict) -> dict:
    """Agrega una nueva carta a la mano y retorna la carta agregada"""
    nueva_carta = carta_aleatoria()
    mano['tam'] += 1
    
    if mano['tam'] == 3:
        mano['carta3'] = nueva_carta
    elif mano['tam'] == 4:
        mano['carta4'] = nueva_carta
    elif mano['tam'] == 5:
        mano['carta5'] = nueva_carta
    
    return nueva_carta


def contar_puntos_mano(mano: dict) -> int:
    """Cuenta los puntos totales de una mano"""
    puntos = 0
    num_ases = 0
    
    # Contar puntos de todas las cartas
    for i in range(1, mano['tam'] + 1):
        carta = mano[f'carta{i}']
        puntos += carta['valor']
        if carta['nombre'] == 'As':
            num_ases += 1
    
    # Ajustar el valor de los ases si es necesario
    # Si tenemos más de 21 puntos y hay ases, convertir ases de 11 a 1
    while puntos > 21 and num_ases > 0:
        puntos -= 10  # Cambiar un as de 11 a 1 (restar 10)
        num_ases -= 1
    
    return puntos


def casa_debe_continuar(mano_casa: dict) -> bool:
    """Determina si la casa debe pedir otra carta según las reglas del Blackjack"""
    puntos = contar_puntos_mano(mano_casa)
    # La casa debe pedir carta si tiene menos de 17 puntos
    return puntos < 17
