"""
Desarrollar un programa que cargue los datos de un triángulo. Implementar una clase con
los métodos para inicializar los atributos, imprimir el valor del lado con un tamaño mayor y
el tipo de triángulo que es (equilátero, isósceles o escaleno).

"""

class Triangulo:
    def _init_(self):
        self.lado1= None
        self.lado2= None
        self.lado3= None

    def dar_l1 (self,l1):
        self.lado1 = l1
    def dar_l2 (self,l2):
        self.lado2 = l2
    def dar_l3 (self,l3):
        self.lado3 = l3

    def dar_resultado(self):
        if self.lado1 == self.lado2 and self.lado2 == self.lado3:
            return "el triangulo es equilatero"
        elif self.lado1 == self.lado2 or self.lado1 == self.lado3 or self.lado2 == self.lado3:
            return "es isósceles"
        else:
            return "escaleno"