"""
====================================================================
EXERCÍCIO: Radar de Velocidade
====================================================================

OBJETIVO:
    Ler a velocidade de um carro e informar se o motorista está
    dentro do limite permitido ou se foi multado.

ENTRADA (via input):
    - Velocidade do carro em km/h (int ou float): ex. 85

REGRAS (Limite da via: 80 km/h):
    - Até 80 km/h       -> Exiba: "Dentro do limite. Boa viagem!"
    - De 81 a 100 km/h  -> Exiba: "Multa leve! Reduza a velocidade."
    - Acima de 100 km/h -> Exiba: "Multa grave! Velocidade muito alta."

EXEMPLO DE SAÍDA ESPERADA:
    Qual a velocidade do carro (km/h)? 92
    Multa leve! Reduza a velocidade.
====================================================================
"""

# Escreva sua solução abaixo:

velocidade = int(input("qual a velocidde do carro?"))

if velocidade <= 80:
    print("Dentro do Limite. Boa viagem!")
elif velocidade <= 100:
    print("Multa leve! Reduza a velocidade")
else:
    print("Multa grave! Velocidade muito alta")