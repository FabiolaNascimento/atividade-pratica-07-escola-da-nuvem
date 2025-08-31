import statistics

# Exemplo de leitura de log (um arquivo de texto simples com tempos em cada linha)
with open("log_treinamento.txt", "r", encoding="utf-8") as f:
    tempos = [float(linha.strip()) for linha in f if linha.strip()]

media = statistics.mean(tempos)
desvio = statistics.pstdev(tempos)  # desvio padrão populacional

print(f"Tempos de execução: {tempos}")
print(f"Média: {media:.2f}")
print(f"Desvio padrão: {desvio:.2f}")
