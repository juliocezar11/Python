"""
====================================================================
EXERCÍCIO: Sistema de Login Simples
====================================================================

OBJETIVO:
    Verificar se o usuário e a senha digitados estão corretos para
    liberar o acesso ao sistema.

ENTRADAS (via input):
    - Nome de usuário (texto)
    - Senha (texto)

REGRAS DE ACESSO (Credenciais corretas: usuario = "admin" e senha = "1234"):
    - Se o usuário for "admin" E a senha for "1234":
      -> Exiba: "Acesso permitido! Bem-vindo ao sistema."
    - Caso contrário:
      -> Exiba: "Acesso negado! Usuário ou senha incorretos."

EXEMPLO DE SAÍDA ESPERADA:
    Usuário: admin
    Senha: 1234
    Acesso permitido! Bem-vindo ao sistema.
====================================================================
"""

# Escreva sua solução abaixo:

usuario = input("Digite seu nome de usuário: ")
senha = input("Digite a sua senha: ")

if usuario == "admin" and senha == "1234":
    print("Acesso permitido! Bem-vindo ao sistema.")
else:
    print("Acesso negado! Usuário ou senha incorretos.")