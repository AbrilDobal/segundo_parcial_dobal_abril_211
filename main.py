from especificas import *
from partida import *
from matriz import *
from colorama import init, Fore, Style
init(autoreset=True)

def main():
    with open("partidas.txt", "r") as archivo:
        estadisticas = {
            "X": 0,
            "O": 0,
            "Empates": 0
        }

        partida = leer_partida(archivo)
        partidas_procesadas = 0

        while partida != None:
            matriz_partida = obtener_matriz_partida(partida)

            lista_ganadores = verificar_partida(matriz_partida)

            print(Fore.WHITE + Style.BRIGHT + f"----- Partida {partidas_procesadas + 1} -----")
            mostrar_matriz(matriz_partida)

            ganador = definir_ganador(lista_ganadores)
            actualizar_estadisticas(estadisticas, ganador)

            partidas_procesadas = partidas_procesadas + 1
            partida = leer_partida(archivo)

        mostrar_estadisticas(estadisticas, partidas_procesadas)


if __name__ == "__main__":
    main()