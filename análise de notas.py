# ============================================
# EXERCÍCIO 2: Análise de Notas
# AUTOR: Samurai Praia
# DATA: 11 Fevereiro 2026
# TEMA: Listas em Python - Análise de dados 
# ============================================

print("\n=== SISTEMA DE NOTAS ===")

notas = []
quantidade = int(input("Quantas notas deseja inserir? "))

# Inserir notas
for i in range(quantidade):
    nota = float(input(f"Nota {i+1}: "))
    notas.append(nota)

# Análise
print("\n📊 ANÁLISE DAS NOTAS:")
print(f"Notas inseridas: {notas}")
print(f"Maior nota: {max(notas)}")
print(f"Menor nota: {min(notas)}")
print(f"Média: {sum(notas) / len(notas):.2f}")
print(f"Quantidade de notas: {len(notas)}")

# Aprovados (nota >= 60)
aprovados = [nota for nota in notas if nota >= 60]
print(f"Aprovados (≥60): {len(aprovados)} alunos")
print(f"Reprovados (<60): {len(notas) - len(aprovados)} alunos")