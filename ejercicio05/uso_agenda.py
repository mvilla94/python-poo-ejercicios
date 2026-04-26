from agenda import Agenda

agenda = Agenda()

while True:
    print("\n--- AGENDA ---")
    print("1. Añadir Contacto")
    print("2. Lista de Contactos")
    print("3. Buscar Contacto")
    print("4. Editar Contacto")
    print("5. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        agenda.añadir_contacto()

    elif opcion == "2":
        print(agenda.listar_contactos())

    elif opcion == "3":
        print(agenda.buscar_contacto())

    elif opcion == "4":
        print(agenda.editar_contacto())

    elif opcion == "5":
        print("Saliendo...")
        break

    else:
        print("Opción no válida")