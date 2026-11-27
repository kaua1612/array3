'''
6.	Baseie-se na série de Fibonacci formada pela sequência: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, etc. 
Desenvolver uma estrutura modular com uma função que recebe através 
de parâmetro um número indicando a posição do termo e retorna o valor correspondente na sequência de Fibonacci.
'''

def fibonacci(num):
    ultimo = 1
    penultimo = 1

    if num <= 0:
        return "Digite uma posição válida!"

    if num <= 2:
        return 1

    for i in range(2, num):
        resultado = ultimo + penultimo

        penultimo = ultimo
        ultimo = resultado

    return ultimo


print(fibonacci(int(input("Digite a posição que você deseja saber: "))))


num1 = return 1