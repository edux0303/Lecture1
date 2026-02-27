'''''
prodotto_nome = "Laptop"
prodotto1_prezzo = 12000.00
prodotto1_quantita = 5


prodotto2_nome = "Mouse"
prodotto2_prezzo = 12.0
prodotto2_quantita = 15

valore_magazzino = prodotto1_quantita * prodotto1_prezzo + prodotto2_quantita * prodotto2_prezzo
print(f' Il valore totale del magazzino è {valore_magazzino }')
'''

"""
class Prodotto:
    aliquota_iva = 0.22
    def __init__(self, name: str, price: float, quantity: int, supplier: str):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.supplier = supplier

    def valore(self):
        return self.price * self.quantity
    def valore_netto(self):
        return self.price*self.quantity

    def valore_lordo(self):
        netto = self.valore_netto()
        lordo = netto* (1+self.aliquota_iva)
        return lordo
    @classmethod
    def costruttore (cls,name, price, supplier):
        pass

    @staticmethod
    def applica_sconto(prezzo,percentuale):
        pass


my_product1 = Prodotto(name="Laptop", price=1200.00, quantity=12, supplier="ABC")

print(my_product1.valore())
"""

#Si modifichi la classe cliente in maniera tale che la proprieta categoria sia "protetta" e accetti solo (Gold, Silver, Bronze)
class Cliente:
    def __init__(self, name: str, email: str, categoria: str):
        self.name = name
        self.email = email
        self.categoria = categoria  # chiama il setter

    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, categoriaIn):
        categorie_valide = {"Gold", "Silver", "Bronze"}
        if categoriaIn not in categorie_valide:
            raise ValueError(f"Categoria '{categoriaIn}' non valida. Scegli tra Gold, Silver, Bronze.")
        self._categoria = categoriaIn

    def descrizione(self):
        return f'Cliente {self.name} ({self.categoria}) - {self.email}'


c1 = Cliente(name="Mario Bianchi", email="s311333@studenti.polito.it", categoria="Gold")
c2 = Cliente(name="Carlo Masone", email="carlo.masone.polito.it", categoria="Platinum")
print(c2.descrizione())