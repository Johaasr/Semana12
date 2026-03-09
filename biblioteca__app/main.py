from modelos.libro import Libro
from modelos.usuario import Usuario
from servicios.biblioteca_servicio import Biblioteca_Servicio

def menu():

    biblioteca = BibliotecaServicio()

    while True:

        print("\n--- BIBLIOTECA DIGITAL ---")
        print("1. Registrar usuario")
        print("2. Añadir libro")
        print("3. Prestar libro")
        print("4. Buscar libro por titulo")
        print("5. Ver libros de usuario")
        print("6. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":

            nombre = input("Nombre usuario: ")
            id_usuario = input("ID usuario: ")

            usuario = Usuario(nombre, id_usuario)

            biblioteca.registrar_usuario(usuario)

        elif opcion == "2":

            titulo = input("Titulo: ")
            autor = input("Autor: ")
            categoria = input("Categoria: ")
            isbn = input("ISBN: ")

            libro = Libro(titulo, autor, categoria, isbn)

            biblioteca.agregar_libro(libro)

        elif opcion == "3":

            id_usuario = input("ID usuario: ")
            isbn = input("ISBN libro: ")

            biblioteca.prestar_libro(id_usuario, isbn)

        elif opcion == "4":

            titulo = input("Titulo: ")

            biblioteca.buscar_por_titulo(titulo)

        elif opcion == "5":

            id_usuario = input("ID usuario: ")

            biblioteca.libros_usuario(id_usuario)

        elif opcion == "6":

            print("Saliendo...")
            break

        else:
            print("Opcion invalida")


if __name__ == "__main__":
    menu()
