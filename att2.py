'''
 Determinada empresa vende 10 artigos diferentes. Para cada artigo, a empresa
o identifica com um código numérico e o preço de venda. Faça um algoritmo para ler
os 10 artigos e exibir o código e o preço dos 3 artigos mais caros da empresa.
'''

codigos = []
precos = []


for i in range(10):
    codigo = int(input(f"Insira o {i+1}º codigo: "))
    codigos.append(codigo)
    preco = float(input("Insira o valor: "))
    precos.append(preco)

print("\n--- 3 ARTIGOS MAIS CAROS ---")


for i in range(3):
    maior_preco = max(precos)
    posicao = precos.index(maior_preco)
    codigoCaro = codigos[posicao]
    
    print(f"{i+1}º mais caro -> Código: {codigoCaro} | Preço: R$ {maior_preco:.2f}")
    
    precos.pop(posicao)
    codigos.pop(posicao)