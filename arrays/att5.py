'''
Crie um programa que gere um vetor com 100 números inteiros aleatórios entre 1 e 1000. Calcule a média desses números.
'''
numeros = [ ]

import random

for i in range(100):
    n = random.randrange(1,1001)
    numeros.append(n)
    
    
media = sum(numeros) / len(numeros)

print(media)