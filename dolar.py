import requests

class Dolar:
    def tipo_dolar_compra(self,tipo):
        url=requests.get(f"https://dolarapi.com/v1/dolares/{tipo}")
        dolar_tipo = url.json()
        compra=dolar_tipo["compra"]
        return compra
        
    def tipo_dolar_venta(self,tipo):
        url=requests.get(f"https://dolarapi.com/v1/dolares/{tipo}")
        dolar_tipo = url.json()
        venta=dolar_tipo["venta"]
        return venta



