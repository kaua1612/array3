'''
5.	Desenvolver uma estrutura modular com uma função que recebe 
através de parâmetro um número inteiro e retorna o fatorial deste número.
'''

def fatorial(valor):
    res = valor
    for i in range(valor,0,-1):
        print(f"{res} X {i} = {res*i}")
        res = res*i
fatorial(int(input("Digite um valor: ")))