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



# trocar um pedaço do texto 
novo_email = email.replace("gmail.com", "yahoo.com.br", 2)
print(novo_email)

nome = "julio cezar"
nome = nome.capitalize()
print(nome)
nome = nome.title()
print(nome)
nome = nome.upper()
print(nome)

# formatação numérica 
faturamento = 1_000
custo = 600

lucro = faturamento - custo
margem = lucro / faturamento
# texto = "O lucro foi de " +  str(lucro) + " e o faturamento foi de " +  str(faturamento)
texto = f"O lucro foi de  {lucro:,.2f} e o faturamento foi de {faturamento:,.2f} e a margem foi de {margem:.0%}"
print(texto)

# exercicio
nome = "julio cezar monteiro"
email = "emailfalsodojulio@gmail.com"

# descubra o servidor do email 
posicao = email.find("@")
servidor = email[posicao:]
print(servidor)

# descubra o 1º nome do usuário
posicao_espaco = nome.find(" ")
primeiro_nome = nome[:posicao_espaco]
primeiro_nome = primeiro_nome.capitalize()
print(primeiro_nome)


# criar uma mensagem personalizada dizendo "Usuário tal foi cadastrado no email tal"

mensagem = f"Usuário {primeiro_nome} foi cadastrado com sucesso no {email}"
print(mensagem)