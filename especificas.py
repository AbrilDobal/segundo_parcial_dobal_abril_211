def my_slicing(cadena: str, inicio: int, final: int) -> str:
    """Devuelve una subcadena desde inicio hasta final (sin incluir final).
    
    Args:
        cadena (str): La cadena de la cual se extraerá la subcadena.
        inicio (int): Índice de inicio de la subcadena.
        final (int): Índice final (no incluido) de la subcadena.
    
    Returns:
        str: La subcadena extraída.
    """
    sub_cadena = ""
    for i in range(inicio, final, 1):
        sub_cadena = sub_cadena + cadena[i]
    return sub_cadena


def esta_en_lista(lista: list, valor) -> bool:
    """Devuelve True si el valor está en la lista, sino False.
    
    Args:
        lista (list): La lista donde se buscará el valor.
        valor: El valor a buscar en la lista.
    
    Returns:
        bool: True si el valor está en la lista, False en caso contrario.
    """
    for elemento in lista:
        if elemento == valor:
            return True
    return False