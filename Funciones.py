#PRUEBA PROGRAMACION N.4 iAN ROJAS Y FELIPE SANTIBAÑEZ, FUNCIONES
from validciones import validar_titulo, validar_copias, validar_prestamo

def mostrar_menu():
    """Muestra las opciones del menú principal en pantalla."""
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar libro")
    print("2. Buscar libro")
    print("3. Eliminar libro")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar libros")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    """Lee y retorna la opción elegida por el usuario (número validado entre 1 y 6)."""
    opcion_str = input("Ingrese una opción: ")
    try:
        opcion = int(opcion_str)
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Opción inválida. Debe ingresar un número entre 1 y 6.")
            return -1
    except ValueError:
        print("Opción inválida. Debe ingresar un número entre 1 y 6.")
        return -1


def agregar_libro(lista):
    print("\n--- Agregar Libro ---")

    titulo = input("Ingrese el título del libro: ")
    if not validar_titulo(titulo):
        print("Error: El título no puede estar vacío ni ser solo espacios en blanco.")
        return

    copias_str = input("Ingrese la cantidad de copias disponibles: ")
    if not validar_copias(copias_str):
        print("Error: Las copias deben ser un número entero mayor o igual a cero.")
        return

    prestamo_str = input("Ingrese el período de préstamo en días: ")
    if not validar_prestamo(prestamo_str):
        print("Error: El período de préstamo debe ser un número entero mayor que cero.")
        return

    libro = {
        "titulo": titulo.strip(),
        "copias": int(copias_str),
        "prestamo": int(prestamo_str),
        "disponible": False
    }

    lista.append(libro)
    print(f"Libro '{libro['titulo']}' agregado exitosamente.")


def buscar_libro(lista, titulo):
    for i in range(len(lista)):
        if lista[i]["titulo"] == titulo:
            return i
    return -1


def eliminar_libro(lista):
    print("\n--- Eliminar Libro ---")
    titulo = input("Ingrese el título del libro a eliminar: ")
    posicion = buscar_libro(lista, titulo)

    if posicion != -1:
        lista.pop(posicion)
        print(f"Libro '{titulo}' eliminado exitosamente.")
    else:
        print(f"El libro '{titulo}' no se encuentra registrado.")


def actualizar_disponibilidad(lista):
    for i in range(len(lista)):
        if lista[i]["copias"] >= 1:
            lista[i]["disponible"] = True
        else:
            lista[i]["disponible"] = False


def mostrar_libros(lista):
    actualizar_disponibilidad(lista)

    if len(lista) == 0:
        print("\nNo hay libros registrados en el sistema.")
        return

    print("\n=== LISTA DE LIBROS ===")
    for i in range(len(lista)):
        libro = lista[i]
        estado = "DISPONIBLE" if libro["disponible"] else "SIN COPIAS"
        print(f"Título: {libro['titulo']}")
        print(f"Copias: {libro['copias']}")
        print(f"Préstamo: {libro['prestamo']}")
        print(f"Estado: {estado}")
        print("*" * 45)
