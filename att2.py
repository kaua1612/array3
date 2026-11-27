'''
 Determinada empresa vende 10 artigos diferentes. Para cada artigo, a empresa
o identifica com um código numérico e o preço de venda. Faça um algoritmo para ler
os 10 artigos e exibir o código e o preço dos 3 artigos mais caros da empresa.
'''

codigos = []
precos = []

for i in range(10):
    codigo = int(input(f"Insira o {i+1}° codigo: "))
    codigos.append(codigo)
    preco = float(input(f"Insira o valor: "))
    precos.append(preco)