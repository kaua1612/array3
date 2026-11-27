'''
4.	Desenvolver uma estrutura modular com uma função que recebe através de
parâmetro um número inteiro que corresponde a um mês do ano e retorna com o nome 
desse mês. Por exemplo, se o mês enviado for 1 a função deverá retorna janeiro, 
se o mês enviado for 2 a função deverá retornar fevereiro e assim por diante.
'''
def mes(valor):
    if valor == 1:
        print("janeiro")
        
    elif valor == 2:
        print("Fevereiro")
    elif valor == 3:
            print("Março")
    elif valor == 4:
            print("Abril")
    elif valor == 5:
            print("Maio")
    elif valor == 6:
            print("Junho")
    elif valor == 7:
            print("Julho")
    elif valor == 8:
            print("Agosto")
    elif valor == 9:
            print("Setembro")
    elif valor == 10:
            print("Outubro")
    elif valor == 11:
            print("Novembro")
    elif valor == 12:
            print("Dezembro")
            
mes(int(input("Digite o numero ai: ")))

         

