import csv

# Dados fictícios
dados = [
    ["Nome", "Idade", "Cidade"],
    ["Fabiola", 36, "Goiás"],
    ["Rafael", 40, "São Paulo"],
    ["Maria", 25, "Rio de Janeiro"]
]

with open("pessoas.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(dados)

print("Arquivo 'pessoas.csv' criado com sucesso!")
