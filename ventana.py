import tkinter as tk
from dolar import Dolar

class Ui(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Cotización del Dólar")
        self.logica=Dolar()
        self.configure(padx=50, pady=20)
        self.resizable(False, False)
        self.compra_var = tk.StringVar(value="---")
        self.venta_var = tk.StringVar(value="---")
        self.marco = self.crear_marco()
        self.crear_fila_titulos()
        self.crear_fila_valores()
        self.crear_fila_botones()
        self.actualizar("oficial")
 
    def crear_marco(self):
        marco = tk.Frame(self, highlightbackground="black", highlightthickness=2, padx=20, pady=15)
        marco.pack()
        return marco
 
    def crear_fila_titulos(self):
        fila = tk.Frame(self.marco)
        fila.pack(fill="x")
        tk.Label(fila, text="Compra", font=("Arial", 18, "bold"),width=6, anchor="center").grid(row=0, column=0, padx=40)
        tk.Label(fila, text="Venta", font=("Arial", 18, "bold"),width=6, anchor="center").grid(row=0, column=1, padx=20)
 
    def crear_fila_valores(self):
        fila = tk.Frame(self.marco)
        fila.pack(fill="x", pady=(0, 15))
        tk.Label(fila, textvariable=self.compra_var, font=("Arial", 18),width=6, anchor="center").grid(row=0, column=0, padx=40)
        tk.Label(fila, textvariable=self.venta_var, font=("Arial", 18),width=6, anchor="center").grid(row=0, column=1, padx=30)
 
    def crear_fila_botones(self):
        fila = tk.Frame(self.marco)
        fila.pack(fill="x")
        tipos = [
            ("Oficial", "oficial"),
            ("Cripto", "cripto"),
            ("Tarjeta", "tarjeta"),
            ("Blue", "blue"),
        ]
        for texto, tipo in tipos:
            btn = tk.Button(
                fila,
                text=texto,
                width=8,
                command=lambda t=tipo: self.actualizar(t),
            )
            btn.pack(side="left", padx=5)
 
    def actualizar(self, tipo):
        compra=self.logica.tipo_dolar_compra(tipo)
        venta=self.logica.tipo_dolar_venta(tipo)
        self.compra_var.set(compra)
        self.venta_var.set(venta)
        

app=Ui()
app.mainloop()