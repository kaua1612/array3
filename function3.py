'''
Desenvolver uma estrutura modular com uma função que recebe através 
de parâmetro dois números inteiros e retorna um valor
booleano indicando se o primeiro número é múltiplo do segundo.
'''

def booleano (valor1, valor2):
    if valor1 % valor2 == 0:
        print(True)
    else:
        print(False)

booleano(int(input("Digite seu primeiro número: ")), valor2=(int(input("Digite o segundo valor: "))))
