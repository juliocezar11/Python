""" Calculadora com while """
while True:
    primeiro_valor = (input("Digite o primeiro valor"))
    segundo_valor = (input("Digite o segundo valor"))
    operador = input("digite um operador (+-/*): ")

    numero_validos = None
    num_1_float = 0
    num_2_float = 0

    try:
        num_1_float = float(primeiro_valor)
        num_2_float = float(segundo_valor)
        numero_validos = True
    except:
        numero_validos = None

    if numero_validos is None:
        print("Um ou ambos os números digitados são invalidos")
        continue

    operadores_permitidos = "+-/*"

    if operador not in operadores_permitidos:
        print("Operador Invalido")
        continue

    if len(operador) > 1:
        print("Digite apenas um operador.")
        continue

    print("Realizando a sua conta. Confira o resultado abaixo.")
    if operador == "+":
        print(num_1_float + num_2_float)
    elif operador == "-":
        print(num_1_float - num_2_float)
    elif operador == "/":
        print(num_1_float / num_2_float)
    elif operador == "*":
        print(num_1_float * num_2_float)
    else:
        print("Nunca deveria chegar aqui")

    sair = input("Quer sair? [s]im: ").lower().startswith("s")

    if sair is True:
        break
