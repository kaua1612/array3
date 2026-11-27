meses = [
    "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
    "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
]

tempAno = []

# Pede as 12 temperaturas usando um laço
for i in range(12):
    temp = float(input(f"Digite a temperatura do mês de {meses[i]} ({i + 1}): "))
    tempAno.append(temp)

# Encontra a maior e a menor temperatura
maiorTemp = max(tempAno)
menorTemp = min(tempAno)

# Descobre a posição (índice) onde cada uma está na lista
indiceMaior = tempAno.index(maiorTemp)
indiceMenor = tempAno.index(menorTemp)

# Mostra os resultados (soma +1 no índice porque listas começam em 0)
print(f"\nMaior temperatura: {maiorTemp}°C em {indiceMaior + 1} - {meses[indiceMaior]}")
print(f"Menor temperatura: {menorTemp}°C em {indiceMenor + 1} - {meses[indiceMenor]}")