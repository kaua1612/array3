'''
7.	Desenvolver uma estrutura modular com uma função que calcula e retorna o Gasto Energético Basal (GEB), utilizando as seguintes fórmulas:
●	Para os homens: GEB = 66.47 + (13.75 * PC) + (5 * Alt) – (6.76 * I);
●	Para as mulheres: GEB = 655.1 + (9.56 * PC) + (1.85 * Alt) – (4.67 * I);
Onde: PC- Peso Corporal em “kg”; Alt- altura em “cm” e I- Idade. Obs. No corpo do programa principal 
deve-se obter os dados de entrada: sexo, peso corporal, altura e idade e a função deverá receber 
estes dados através de parâmetros retornando o gasto energético basal calculado.
'''

def geb (sex, pc, alt, i):

    
    if sex == 1:
        resultado = 66.47 + (13.75 * pc) + (5 * alt) - (6.76 * i)
        print(resultado)
    
    else:
        resultado = 655.1 + (9.56 * pc) + (1.85 * alt) -(4.67 * i)
        print(resultado)
    
geb (sex = int(input("Digite 1 - para homem ou 2 para mulher: ")),pc = float(input("Digite seu pego em kg: ")),alt = float(input("Digite a sua altura em cm: ")),i = int(input("Digite a sua idade: ")))