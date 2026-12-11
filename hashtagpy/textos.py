faturamento = 1000
custo = 600

lucro = faturamento - custo
# texto = "O lucro foi de " +  str(lucro) + " e o faturamento foi de " +  str(faturamento)
texto = f"O lucro foi de  {lucro} e o faturamento foi de {faturamento}"
print(texto)

email = " EMAIL_FALSO@gmail.com "

email = email.lower() # colocar em letra minúscula
email = email.strip() # ajustar espaçoes vazios
print(email)

# tamanho
print(len(email))

# posição
posicao = email.find("@")
print(posicao)

# pedaços do texto 
servidor = email[posicao+1:]
print(servidor)

