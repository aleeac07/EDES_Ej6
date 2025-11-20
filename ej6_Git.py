import random
import math

class Estadistica:
    def __init__(self, cantidad):
        if cantidad < 1000:
            raise ValueError("La cantidad mínima es 1000 números.")
        self.cantidad = cantidad
        self.lista = []
        self.media = 0
        self.varianza = 0
        self.desviacion = 0

    def generar_numeros(self):
        self.lista = [random.random() for _ in range(self.cantidad)]
        print(f"Se generaron {self.cantidad} números entre 0 y 1.")

    def calcular_media(self):
        self.media = sum(self.lista) / self.cantidad
        print(f"Media calculada: {self.media}")

    def calcular_varianza(self):
        if self.media == 0:
            self.calcular_media()
        self.varianza = sum((x - self.media) ** 2 for x in self.lista) / self.cantidad
        print(f"Varianza calculada: {self.varianza}")

    def calcular_desviacion(self):
        if self.varianza == 0:
            self.calcular_varianza()
        self.desviacion = math.sqrt(self.varianza)
        print(f"Desviación estándar calculada: {self.desviacion}")

    def __str__(self):
        return (f"Cantidad: {self.cantidad}\n"
                f"Media: {self.media}\n"
                f"Varianza: {self.varianza}\n"
                f"Desviación estándar: {self.desviacion}\n")

if __name__ == "__main__":
    
    cantidad = int(input("¿Cuántos números desea generar? (mínimo 1000): "))
    
    estad = Estadistica(cantidad)

    estad.generar_numeros()
    estad.calcular_media()
    estad.calcular_varianza()
    estad.calcular_desviacion()
