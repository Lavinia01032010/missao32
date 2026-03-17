try:
    numero = int(input("Digite um número inteiro: "))
    print("Você digitou o número: ", numero)

except ValueError:
    print("Erro: você deve digitar um número inteiro")
