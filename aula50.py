"""
Execício
exiba os índices da lista
0 Julio
1 Maria
2 Luiz
"""
lista = ['Julio', 'Maria', 'Luiz']
indices = range(len(lista))

print(indices)

for indice in indices:
    print(indice, lista[indice], type(lista[indice]))