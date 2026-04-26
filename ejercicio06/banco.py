"""
En un banco tienen clientes que pueden hacer depósitos y extracciones de dinero. El banco
requiere también al final del día calcular la cantidad de dinero que se ha depositado.
Se deberán crear dos clases, la clase cliente y la clase banco. La clase cliente tendrá los
atributos nombre y cantidad y los métodos __init__, depositar, extraer, mostrar_total.
La clase banco tendrá como atributos 3 objetos de la clase cliente y los métodos __init__,
operar y deposito_total.

"""

class Cliente:
    def __init__(self, nombre, cantidad):
        self.nombre = nombre
        self.cantidad = cantidad

    def depositar(self, monto):
        self.cantidad = self.cantidad + monto

    def extraer(self, monto):
        self.cantidad = self.cantidad - monto

    def mostrar_total(self):
        return self.cantidad



#La clase banco tendrá como atributos 3 objetos de la clase cliente y los métodos __init__, operar y deposito_total.
class Banco:
    def __init__(self):
        self.cliente1 = Cliente("Malva", 100)
        self.cliente2 = Cliente("Pablo", 400)
        self.cliente3 = Cliente("Lydia", 500)

    def operar(self):
        self.cliente1.depositar(100)
        self.cliente2.extraer(50)
        self.cliente3.depositar(200)

    def deposito_total(self):
        total = (
            self.cliente1.mostrar_total() +
            self.cliente2.mostrar_total() +
            self.cliente3.mostrar_total()
        )
        return total