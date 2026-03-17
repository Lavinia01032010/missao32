try:
    nome = input("Digite seu nome: ")
    print("Olá, " + nome + "!")
    lista = [1, 2, 3, 4, 5]
    indice = int(input("Digite o indice do elemento que deseja acessar (0-4):"))
    elemento = lista[indice]
except IndexError:
    print("Erro: Índice fora do intervalo da lista.")
else:
    print(f"O elemento no índice {indice} é: {elemento}")