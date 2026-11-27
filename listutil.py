# ==============================================================================
# 1. FUNÇÕES (def)
# Blocos de código reutilizáveis para organizar o programa.
# ==============================================================================
def calcular_media(lista_notas):
    if len(lista_notas) == 0:
        return 0
    return sum(lista_notas) / len(lista_notas)


# ==============================================================================
# 2. ARRAYS / LISTAS ([])
# Guardam vários valores em sequência na mesma variável.
# Índices sempre começam no 0!
# ==============================================================================
alunos = ["Ana", "Bruno", "Carlos", "Diana"]
notas_turma = [8.5, 6.0, 9.2, 4.8]

print("--- 1. ACESSANDO ARRAYS ---")
print(f"Primeiro aluno (índice 0): {alunos[0]} - Nota: {notas_turma[0]}")
print(f"Último aluno (índice -1): {alunos[-1]} - Nota: {notas_turma[-1]}")
print(f"Total de alunos na lista: {len(alunos)}\n")


# ==============================================================================
# 3. LAÇO FOR (Repetição contada)
# Percorre listas ou repete ações um número exato de vezes.
# ==============================================================================
print("--- 2. PERCORRENDO COM FOR E IF/ELSE ---")
aprovados = []
reprovados = []

for i in range(len(alunos)):
    nome = alunos[i]
    nota = notas_turma[i]

    # CONDICIONAIS (if / elif / else): Tomada de decisão
    if nota >= 7.0:
        status = "APROVADO"
        aprovados.append(nome)  # .append() adiciona no final do array
    elif nota >= 5.0:
        status = "RECUPERAÇÃO"
    else:
        status = "REPROVADO"
        reprovados.append(nome)

    print(f"Aluno {i + 1}: {nome} | Nota: {nota} | Status: {status}")

print(f"\nLista de Aprovados: {aprovados}")
print(f"Média geral da turma: {calcular_media(notas_turma):.2f}\n")


# ==============================================================================
# 4. LAÇO WHILE (Repetição condicional)
# Roda enquanto uma condição for verdadeira (ótimo para menus e cadastros).
# ==============================================================================
print("--- 3. CADASTRO INTERATIVO (WHILE) ---")
while True:
    novo_aluno = input("Digite o nome de um novo aluno (ou 'sair' para encerrar): ")
    
    if novo_aluno.lower() == 'sair':
        break  # Interrompe e sai do laço while imediatamente
        
    nova_nota = float(input(f"Digite a nota de {novo_aluno}: "))
    
    alunos.append(novo_aluno)
    notas_turma.append(nova_nota)
    print(f"{novo_aluno} adicionado com sucesso!\n")


# ==============================================================================
# 5. DICIONÁRIOS ({}) - O próximo nível depois dos Arrays
# Em vez de usar números (0, 1, 2), usa "chaves" com nomes para guardar dados.
# ==============================================================================
print("\n--- 4. RESUMO FINAL (DICIONÁRIO) ---")
boletim = {}

for i in range(len(alunos)):
    boletim[alunos[i]] = notas_turma[i]  # Chave = Nome, Valor = Nota

for nome, nota in boletim.items():
    print(f"{nome} -> {nota}")