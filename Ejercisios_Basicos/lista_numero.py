"""
Crea una clase ListaNumeros con:
Atributo: numeros (una lista de números)
Método __len__: Devuelve la cantidad de números.
Método __getitem__: Devuelve el número en la posición indicada (para usar lista[0]).
Método __contains__: Verifica si un número está en la lista (para usar 2 in lista).
Método __add__: Suma dos objetos ListaNumeros y devuelve uno nuevo.
"""
class ListaNumeros:
    def __init__(self, numeros):
        self.numeros = numeros
    
    def __len__(self):
        return len(self.numeros)

    def __getitem__(self, indice):
        return self.numeros[indice]

    def __contains__(self, numero):
        return numero in self.numeros

    def __add__(self, otra_lista):
        return ListaNumeros(self.numeros + otra_lista.numeros)


# ✅ AQUÍ AFUERA EMPIEZA EL PROGRAMA
mi_lista = ListaNumeros([12, 3, 4, 5, 6, 7, 8, 8])

print(f"Cantidad de números: {len(mi_lista)}") 
print(f"El primer número es: {mi_lista[0]}")
print(f"¿El 5 está en la lista?: {5 in mi_lista}") 

otra_lista = ListaNumeros([100, 200])
nueva_lista = mi_lista + otra_lista
print(f"Lista combinada: {nueva_lista.numeros}")