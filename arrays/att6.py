'''
Questão 01 — Cadastro de números

Faça um programa em Python que:
1. Crie uma lista vazia chamada numeros.
2. Peça ao usuário para digitar 8 números inteiros.
3. Armazene todos os números na lista.
4. Ao terminar, mostre:
   - Todos os números digitados.
   - A soma de todos os números.
   - A média dos números.
   - Quantos números são pares.
   - Quantos números são ímpares.
   - O maior e o menor número da lista.
'''
qtdnI = 0
qtdnP = 0
num = [ ]

for i in range(8):
   n = int(input(f"Digite o seu {i+1}° Numero: "))
   num.append(n)

print(num)
print("A soma dos numeros é",sum(num))
print(sum(num)/8)
for i in range(len(num)):
   if i % 2 == 0:
      qtdnP += 1 
   else: 
      qtdnI += 1 
print("A quantidade de numeros pares são: ",qtdnP)
print("A quantidade de numeros impares são: ",qtdnI)
print(max(num))
print(min(num))