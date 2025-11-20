import random
import math
import tkinter as tk
from tkinter import messagebox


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

    def calcular_media(self):
        self.media = sum(self.lista) / self.cantidad

    def calcular_varianza(self):
        if self.media == 0:
            self.calcular_media()
        self.varianza = sum((x - self.media) ** 2 for x in self.lista) / self.cantidad

    def calcular_desviacion(self):
        if self.varianza == 0:
            self.calcular_varianza()
        self.desviacion = math.sqrt(self.varianza)


class Aplicacion:
    def __init__(self, root):
        self.root = root
        self.root.title("Estadística con Tkinter (sin Matplotlib)")

        tk.Label(root, text="Cantidad de números (mínimo 1000):").pack(pady=5)

        self.entry = tk.Entry(root)
        self.entry.pack(pady=5)

        tk.Button(root, text="Generar y mostrar", command=self.ejecutar).pack(pady=10)

        self.resultado = tk.Label(root, text="", justify=tk.LEFT, font=("Arial", 11))
        self.resultado.pack(pady=10)

        self.canvas = tk.Canvas(root, width=900, height=350, bg="white")
        self.canvas.pack(pady=10)

    def ejecutar(self):
        try:
            cantidad = int(self.entry.get())
            est = Estadistica(cantidad)

            est.generar_numeros()
            est.calcular_media()
            est.calcular_varianza()
            est.calcular_desviacion()

            # Mostrar resultados
            texto = (f"Media: {est.media:.5f}\n"
                     f"Varianza: {est.varianza:.5f}\n"
                     f"Desviación estándar: {est.desviacion:.5f}")
            self.resultado.config(text=texto)

            self.dibujar_grafico(est)

        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def dibujar_grafico(self, est):
        self.canvas.delete("all")

        ancho = 900
        alto = 350
        margen = 20

        max_val = max(est.lista)
        min_val = min(est.lista)

        # Evitar división entre cero
        if max_val == min_val:
            max_val += 0.01

        escala_y = (alto - 2 * margen) / (max_val - min_val)
        escala_x = (ancho - 2 * margen) / len(est.lista)

        # Dibujar los valores
        for i in range(len(est.lista) - 1):
            x1 = margen + i * escala_x
            y1 = alto - margen - (est.lista[i] - min_val) * escala_y

            x2 = margen + (i + 1) * escala_x
            y2 = alto - margen - (est.lista[i + 1] - min_val) * escala_y

            self.canvas.create_line(x1, y1, x2, y2, fill="blue")

        # Líneas estadísticas
        def linea_h(valor, color, grosor=1):
            y = alto - margen - (valor - min_val) * escala_y
            self.canvas.create_line(
                margen, y, ancho - margen, y,
                fill=color, width=grosor, dash=(4, 2)
            )

        linea_h(est.media, "red", 2)
        linea_h(est.media + est.desviacion, "green")
        linea_h(est.media - est.desviacion, "green")

        # Etiquetas
        self.canvas.create_text(margen+40, 20, text="Media", fill="red", anchor="w")
        self.canvas.create_text(margen+40, 40, text="Media ± desviación", fill="green", anchor="w")


if __name__ == "__main__":
    root = tk.Tk()
    app = Aplicacion(root)
    root.mainloop()