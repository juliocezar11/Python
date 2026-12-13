"""
====================================================================
EXERCÍCIO: Lista de Compras Interativa
====================================================================

OBJETIVO:
    Praticar a criação, adição, leitura e busca de elementos em uma
    lista no Python.

PASSO A PASSO:
    1. Crie uma lista chamada `compras` começando com três itens:
       ["arroz", "feijao", "leite"]

    2. Peça ao usuário (via input) um novo item para adicionar e
       coloque esse item no final da lista usando .append().

    3. Exiba na tela:
       - A lista completa atualizada
       - O primeiro item da lista (índice 0)
       - A quantidade total de itens usando len()

    4. Peça ao usuário o nome de um item para consultar e use `if / else`
       para verificar se ele está na lista:
       - Se estiver     -> Exiba: "Esse item já está na lista!"
       - Caso contrário -> Exiba: "Esse item ainda não foi adicionado."

EXEMPLO DE SAÍDA ESPERADA:
    Digite um item para adicionar: cafe
    Lista atualizada: ['arroz', 'feijao', 'leite', 'cafe']
    Primeiro item: arroz
    Total de itens: 4
    Qual item deseja consultar? leite
    Esse item já está na lista!
====================================================================
"""

# Escreva sua solução abaixo:

lista_compras = ["arroz", "feijão", "leite"]

novo_item = input("adicione um novo item: ")
lista_compras.append(novo_item)

print(lista_compras)
print(lista_compras[0])
print(f"total de itens: {len(lista_compras)}")

item_consultado = input("qual item deseja consultar? ")

if item_consultado in lista_compras:
    print("Esse item já está na lista!")
else:
    print("Esse item ainda não foi adicionado.")
