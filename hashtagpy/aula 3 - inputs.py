faturamento = input("Preencha com o faturamento (apena números)")
faturamento = faturamento.replace("R$", "").replace(", ", ".")
faturamento = float(faturamento)
custo = 600

lucro = faturamento - custo
print(lucro)

