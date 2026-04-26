"""
Realizar una clase que administre una agenda. Se debe almacenar para cada contacto el
nombre, el teléfono y el email. Además deberá mostrar un menú con las siguientes opciones
Añadir contacto

Lista de contactos
Buscar contacto
Editar contacto
Cerrar agenda

"""

class Agenda:
    def __init__(self):
        self.contactos = []


    def añadir_contacto(self):
        nombre= input("Ingrese nombre: ")
        telefono= input("Ingrese telefono: ")
        email= input("Ingrese email: ")

        contacto = {
            "nombre": nombre,
            "telefono": telefono,
            "email": email,

        }

        # guarda el contacto en la lista
        self.contactos.append(contacto)

        print("\033[38;2;255;87;51m✔ Contacto agregado\033[0m")

    def listar_contactos(self):
        if not self.contactos:
            return "No se ha encontrado el contacto"
        else:
            return self.contactos


    def buscar_contacto(self):
        nombre_buscar =input("Ingrese nombre: ")

        for contacto in self.contactos:
            if contacto["nombre"] == nombre_buscar:
                return contacto

        return "No se encontrado el contacto"



