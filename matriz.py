from especificas import *
from colorama import init, Fore, Style
init(autoreset=True)

def inicializar_matriz_cuadrada(valor_inicial) -> list:
    """Crea y devuelve una matriz 3x3 inicializada con el valor dado.
    
    Args:
        valor_inicial: El valor con el que se inicializan todas las celdas.
    
    Returns:
        list: Una matriz 3x3 con todas las celdas inicializadas al valor dado.
    """
    matriz = []
    for i in range(3):
        fila = []
        for j in range(3):
            fila.append(valor_inicial)
        matriz.append(fila)
    return matriz


def cargar_matriz_secuencial(partida: str, matriz: list) -> list:
    """Carga los caracteres de la partida en la matriz secuencialmente.
    
    Args:
        partida (str): String con los 9 caracteres de la partida.
        matriz (list): Matriz 3x3 donde se cargarán los caracteres.
    
    Returns:
        list: La matriz con los caracteres de la partida cargados.
    """
    indice_caracter = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            matriz[i][j] = partida[indice_caracter]
            indice_caracter = indice_caracter + 1
    return matriz


def mostrar_matriz(matriz: list) -> None:
    """Muestra la matriz con formato matricial
    
    Args:
        matriz (list): La matriz 3x3 a mostrar.
    
    Returns:
        None: No retorna ningún valor, solo imprime la matriz en pantalla.
    """
    for fila in matriz:
        linea = ""
        for elemento in fila:
            linea = linea + elemento 
        print(linea)


def verificar_terna(a: str, b: str, c: str) -> str:
    """Devuelve el símbolo si los tres valores son iguales, sino None.
    
    Args:
        a (str): Primer símbolo a comparar.
        b (str): Segundo símbolo a comparar.
        c (str): Tercer símbolo a comparar.
    
    Returns:
        str: El símbolo si los tres son iguales, None en caso contrario.
    """
    if a == b and b == c:
        return a
    return None


def verificar_horizontales(matriz: list, filas: int) -> list:
    """Revisa las filas horizontales y devuelve lista de ganadores.
    
    Args:
        matriz (list): La matriz 3x3 de la partida.
        filas (int): Cantidad de filas a revisar.
    
    Returns:
        list: Lista con los símbolos ganadores encontrados en las filas.
    """
    ganadores = []
    for i in range(filas):
        resultado = verificar_terna(matriz[i][0], matriz[i][1], matriz[i][2])
        if resultado != None and not esta_en_lista(ganadores, resultado):
            ganadores.append(resultado)
    return ganadores


def verificar_verticales(matriz: list, columnas: int) -> list:
    """Revisa las columnas verticales y devuelve lista de ganadores.
    
    Args:
        matriz (list): La matriz 3x3 de la partida.
        columnas (int): Cantidad de columnas a revisar.
    
    Returns:
        list: Lista con los símbolos ganadores encontrados en las columnas.
    """
    ganadores = []
    for j in range(3):
        resultado = verificar_terna(matriz[0][j], matriz[1][j], matriz[2][j])
        if resultado != None and not esta_en_lista(ganadores, resultado):
            ganadores.append(resultado)
    return ganadores


def verificar_diagonal_principal(matriz: list) -> str:
    """Revisa la diagonal principal.
    
    Args:
        matriz (list): La matriz 3x3 de la partida.
    
    Returns:
        str: El símbolo ganador si hay uno en la diagonal principal, None en caso contrario.
    """
    return verificar_terna(matriz[0][0], matriz[1][1], matriz[2][2])


def verificar_diagonal_secundaria(matriz: list) -> str:
    """Revisa la diagonal secundaria.
    
    Args:
        matriz (list): La matriz 3x3 de la partida.
    
    Returns:
        str: El símbolo ganador si hay uno en la diagonal secundaria, None en caso contrario.
    """
    return verificar_terna(matriz[0][2], matriz[1][1], matriz[2][0])


def verificar_partida(matriz: list) -> list:
    """Verifica todas las combinaciones ganadoras y devuelve lista de ganadores.
    
    Args:
        matriz (list): La matriz 3x3 de la partida.
    
    Returns:
        list: Lista con los símbolos ganadores encontrados en la partida.
    """
    ganadores = []
    listas = [
        verificar_horizontales(matriz, 3),
        verificar_verticales(matriz, 3),
        [verificar_diagonal_principal(matriz)],
        [verificar_diagonal_secundaria(matriz)]
    ]
    for lista in listas:
        for ganador in lista:
            if ganador != None and not esta_en_lista(ganadores, ganador):
                ganadores.append(ganador)
    return ganadores