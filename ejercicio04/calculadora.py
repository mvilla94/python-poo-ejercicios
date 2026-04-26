"""
Realizar un programa en el cual se declaren dos valores enteros por teclado utilizando el
metodo _init_. Calcular después la suma, resta, multiplicación y división. Utilizar un
metodo para cada una e imprimir los resultados obtenidos. Llamar a la clase Calculadora.

"""

class Calculadora:
    def __init__(self):
        self.num1 = int(input("Introduce el primer número: "))
        self.num2 = int(input("Introduce el segundo número: "))

    def dar_sumar(self):
        return self.num1 + self.num2
    def dar_resta(self):
        return self.num1 - self.num2
    def dar_multiplicar(self):
        return self.num1 * self.num2
    def dar_dividir(self):
        return self.num1 / self.num2