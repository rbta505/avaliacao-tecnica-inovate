print("Seja bem vindo(a)!")
print("Informe nome, quantidade e preço unitário de cada produto.")
print("Para encerrar, digite 'sair' para o nome do produto.")

produtos = []

while True:
    nome = input("\nNome do produto: ")

    if nome.lower() == "sair":
        break

    quantidade = int(input("Quantidade: "))

    preco = input("Preço unitário: R$ ")
    preco = preco.replace(",", ".")
    preco = float(preco)

    if quantidade <= 0:
        print("Erro: a quantidade deve ser maior que zero.")
        continue

    if preco < 0:
        print("Erro: o preço não pode ser negativo.")
        continue

    produto = {
        "nome": nome,
        "quantidade": quantidade,
        "preco": preco
    }

    produtos.append(produto)

total_compra = 0

for produto in produtos:
    valor_item = produto["quantidade"] * produto["preco"]
    total_compra += valor_item

print(f"\nValor total da compra: R$ {total_compra:.2f}")

if total_compra > 100:
    desconto = total_compra * 0.10
    valor_final = total_compra - desconto

    print("\nParabéns! Sua compra é elegível para o desconto de 10%!")

    print(f"Valor original: R$ {total_compra:.2f}")
    print(f"Valor do desconto: R$ {desconto:.2f}")
    print(f"Valor final da compra: R$ {valor_final:.2f}")

else:
    print(f"\nValor total da compra: R$ {total_compra:.2f}")