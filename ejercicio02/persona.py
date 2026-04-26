"""
Realizar un programa que tenga una clase Persona con las siguientes características. La
clase tendrá como atributos el nombre y la edad de una persona. Implementar los métodos
necesarios para inicializar los atributos, mostrar los datos e indicar si la persona es mayor
de edad o no.
"""
class Persona:
    def __init__(self):
        self.nombre = None
        self.edad = None


    def dar_nombre(self, nombre):
        self.nombre = nombre

    def dar_edad(self, edad):
        self.edad = edad

    def resultado(self):
        if self.edad > 18:
            return "es mayor de edad"
        else:
            return "no es mayor de edad"