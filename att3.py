'''
 Faça um algoritmo que, para um vetor X de 15 elementos inteiros, transforme
para zero todos os elementos que receberem valores negativos, em seguida, exiba
o vetor com as alterações.
'''


elementos = []

for i in range(15):
    elementos.append(int(input(f"Digite o {i+1}° número: ")))
    if elementos[i] < 0 : elementos[i] = 0

print("-"*50)
print(*elementos)