
dicionario = dict()

for i in range(1,6):
    nome_produto = input("Digite o nome do seu produto: ")
    preco_produto = float(input("Digite o preço do seu produto: "))
    dicionario[nome_produto] = preco_produto

soma = sum(dicionario.values())


print("O valor total da sua compra é: ", soma)




