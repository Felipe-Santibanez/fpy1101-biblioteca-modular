#PRUEBA PROGRAMACION N.4 iAN ROJAS Y FELIPE SANTIBAÑEZ, programa principal
from Funciones import (
    mostrar_menu,
    leer_opcion,
    agregar_libro,
    buscar_libro,
    eliminar_libro,
    actualizar_disponibilidad,
    mostrar_libros
)


def main():
    lista_libros = []

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_libro(lista_libros)

        elif opcion == 2:
            print("\n--- Buscar Libro ---")
            titulo = input("Ingrese el título del libro a buscar: ")
            posicion = buscar_libro(lista_libros, titulo)
            if posicion != -1:
                libro = lista_libros[posicion]
                estado = "DISPONIBLE" if libro["disponible"] else "SIN COPIAS"
                print(f"\nLibro encontrado en la posición {posicion}:")
                print(f"Título: {libro['titulo']}")
                print(f"Copias: {libro['copias']}")
                print(f"Préstamo: {libro['prestamo']}")
                print(f"Estado: {estado}")
            else:
                print(f"El libro '{titulo}' no se encuentra registrado.")

        elif opcion == 3:
            eliminar_libro(lista_libros)

        elif opcion == 4:
            actualizar_disponibilidad(lista_libros)
            print("Disponibilidad actualizada para todos los libros.")

        elif opcion == 5:
            mostrar_libros(lista_libros)

        elif opcion == 6:
            print("\nGracias por usar el sistema. Vuelva Pronto")
            break


main()