#PRUEBA PROGRAMACION N.4 iAN ROJAS Y FELIPE SANTIBAÑEZ, VALIDACIONES

def validar_titulo(titulo):
    return titulo.strip() != ""


def validar_copias(copias_str):
    try:
        copias = int(copias_str)
        return copias >= 0
    except ValueError:
        return False


def validar_prestamo(prestamo_str):
    try:
        prestamo = int(prestamo_str)
        return prestamo > 0
    except ValueError:
        return False
