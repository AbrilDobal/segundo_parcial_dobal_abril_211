from especificas import *
from matriz import *
from colorama import init, Fore, Style
init(autoreset=True)

def verificar_contenido(linea: str) -> bool:
    """Verifica si una linea del archivo txt tiene contenido.
    
    Args:
        cadena (str): Linea a verificar.
    
    Returns:
        bool: True si la cadena no está vacía, False en caso contrario.
    """
    hay_contenido = False
    if linea != "":
        hay_contenido = True
    return hay_contenido


def leer_partida(archivo: object) -> str:
    """Lee una línea del archivo de partidas.
    
    Args:
        archivo (_type_): archivo de texto abierto en modo lectura.
    
    Returns:
        str|None: La línea leída como string, o None si no hay más contenido.
    """
    linea = archivo.readline()
    if not verificar_contenido(linea):
        linea = None
    return linea


def obtener_matriz_partida(linea: str) -> list:
    """Convierte una línea del archivo en una matriz 3x3.
    
    Args:
        linea (str): String con los datos de la partida.
    
    Returns:
        list: Una matriz 3x3 con los símbolos de la partida.
    """
    partida = my_slicing(linea, 0, 9)
    matriz_partida = inicializar_matriz_cuadrada(None)
    matriz_partida = cargar_matriz_secuencial(partida, matriz_partida)
    return matriz_partida


def actualizar_estadisticas(estadisticas: dict, resultado: str) -> dict:
    """Incrementa el contador correspondiente al resultado.
    
    Args:
        estadisticas (dict): Diccionario con los contadores de la partida.
        resultado (str): El resultado de la partida ('X', 'O' o 'Empate').
    
    Returns:
        dict: El diccionario de estadísticas actualizado.
    """
    if resultado == "X":
        estadisticas["X"] = estadisticas["X"] + 1
    elif resultado == "O":
        estadisticas["O"] = estadisticas["O"] + 1
    else:
        estadisticas["Empates"] = estadisticas["Empates"] + 1
    return estadisticas


def definir_ganador(lista_ganadores: list) -> str:
    """Determina e imprime el resultado final de la partida.
    
    Args:
        lista_ganadores (list): Lista con los símbolos ganadores encontrados.
    
    Returns:
        str: El símbolo ganador ('X' u 'O') o 'Empate' si no hay ganador único.
    """
    if len(lista_ganadores) == 1:
        gana = lista_ganadores[0]
        if gana == "X":
            print(Fore.CYAN + Style.BRIGHT + "Resultado: Ganó X")
        else:
            print(Fore.YELLOW + Style.BRIGHT + "Resultado: Ganó O")
    else:
        gana = "Empate"
        print(Fore.MAGENTA + Style.BRIGHT + "Resultado: Empate")
    return gana


def mostrar_estadisticas(estadisticas: dict, total_partidas: int) -> None:
    """Muestra el informe final de todas las partidas procesadas.
    
    Args:
        estadisticas (dict): Diccionario con los contadores de victorias y empates.
        total_partidas (int): Cantidad total de partidas procesadas.
    
    Returns:
        None
    """
    print(Fore.WHITE + Style.BRIGHT + "\n====================================")
    print(Fore.WHITE + Style.BRIGHT + "         INFORME FINAL")
    print(Fore.WHITE + Style.BRIGHT + "====================================")
    print("Partidas procesadas: " + Style.BRIGHT + str(total_partidas))
    print(Fore.CYAN   + Style.BRIGHT + "Ganó X:   " + str(estadisticas["X"]))
    print(Fore.YELLOW + Style.BRIGHT + "Ganó O:   " + str(estadisticas["O"]))
    print(Fore.MAGENTA + Style.BRIGHT + "Empates:  " + str(estadisticas["Empates"]))
    print(Fore.WHITE + Style.BRIGHT + "====================================")