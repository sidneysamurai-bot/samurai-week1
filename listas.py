# ============================================
# FICHEIRO: listas.py
# AUTOR: Samurai Praia
# DATA: 11 Fevereiro 2026
# TEMA: Listas em Python - Operações básicas
# ============================================

# --- 1. CRIAR LISTAS ---
print("=== CRIAR LISTAS ===")

frutas = ["maçã", "banana", "laranja", "uva"]
numeros = [10, 20, 30, 40, 50]
vazia = []

print(f"Frutas: {frutas}")
print(f"Números: {numeros}")
print(f"Lista vazia: {vazia}")

# --- 2. ACESSAR ELEMENTOS (ÍNDICES) ---
print("\n=== ACESSAR ELEMENTOS ===")

print(f"Primeira fruta: {frutas[0]}")  # Índice 0 = primeiro
print(f"Segunda fruta: {frutas[1]}")   # Índice 1 = segundo
print(f"Última fruta: {frutas[-1]}")   # Índice -1 = último
print(f"Penúltima: {frutas[-2]}")      # Índice -2 = penúltimo

# --- 3. ADICIONAR ELEMENTOS ---
print("\n=== ADICIONAR ELEMENTOS ===")

frutas.append("morango")  # Adiciona no final
print(f"Após append: {frutas}")

frutas.insert(1, "kiwi")  # Adiciona na posição 1
print(f"Após insert: {frutas}")

# --- 4. REMOVER ELEMENTOS ---
print("\n=== REMOVER ELEMENTOS ===")

frutas.remove("banana")  # Remove item específico
print(f"Após remove: {frutas}")

ultima = frutas.pop()  # Remove e retorna último item
print(f"Removeu: {ultima}")
print(f"Lista agora: {frutas}")

frutas.pop(0)  # Remove item no índice 0
print(f"Após pop(0): {frutas}")

# --- 5. TAMANHO DA LISTA ---
print("\n=== TAMANHO DA LISTA ===")

print(f"Quantidade de frutas: {len(frutas)}")
print(f"Quantidade de números: {len(numeros)}")

# --- 6. VERIFICAR SE ITEM EXISTE ---
print("\n=== VERIFICAR EXISTÊNCIA ===")

if "maçã" in frutas:
    print("✅ Tem maçã na lista!")
else:
    print("❌ Não tem maçã")

if "banana" in frutas:
    print("✅ Tem banana")
else:
    print("❌ Não tem banana")

# --- 7. LOOP SOBRE LISTA ---
print("\n=== ITERAR SOBRE LISTA ===")

print("Frutas disponíveis:")
for fruta in frutas:
    print(f"  - {fruta}")

print("\nNúmeros com índice:")
for i, numero in enumerate(numeros):
    print(f"  Posição {i}: {numero}")

# --- 8. FATIAR LISTAS (SLICING) ---
print("\n=== FATIAR LISTAS ===")

numeros_completos = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(f"Lista completa: {numeros_completos}")
print(f"Primeiros 3: {numeros_completos[0:3]}")  # Índice 0 até 2
print(f"Do 3º ao 7º: {numeros_completos[2:7]}")
print(f"Últimos 3: {numeros_completos[-3:]}")
print(f"Todos menos primeiro: {numeros_completos[1:]}")

# --- 9. ORDENAR LISTAS ---
print("\n=== ORDENAR LISTAS ===")

nomes = ["Sidney", "Ivana", "Issamara", "Apollo"]
print(f"Original: {nomes}")

nomes.sort()  # Ordena alfabeticamente
print(f"Ordenado: {nomes}")

nomes.sort(reverse=True)  # Ordem reversa
print(f"Reverso: {nomes}")

numeros_desordenados = [5, 2, 8, 1, 9, 3]
numeros_desordenados.sort()
print(f"Números ordenados: {numeros_desordenados}")

# --- 10. FUNÇÕES ÚTEIS ---
print("\n=== FUNÇÕES ÚTEIS ===")

valores = [10, 25, 5, 30, 15]

print(f"Lista: {valores}")
print(f"Maior valor: {max(valores)}")
print(f"Menor valor: {min(valores)}")
print(f"Soma total: {sum(valores)}")
print(f"Média: {sum(valores) / len(valores)}")

# --- 11. COPIAR LISTAS ---
print("\n=== COPIAR LISTAS ===")

original = [1, 2, 3]
copia = original.copy()  # Cria cópia independente

copia.append(4)
print(f"Original: {original}")
print(f"Cópia: {copia}")

# --- 12. JUNTAR LISTAS ---
print("\n=== JUNTAR LISTAS ===")

lista1 = [1, 2, 3]
lista2 = [4, 5, 6]

juntada = lista1 + lista2
print(f"Lista 1 + Lista 2: {juntada}")

lista1.extend(lista2)
print(f"Lista 1 após extend: {lista1}")

# --- 13. LIMPAR LISTA ---
print("\n=== LIMPAR LISTA ===")

temp = [1, 2, 3, 4, 5]
print(f"Antes: {temp}")

temp.clear()
print(f"Após clear: {temp}")

# --- 14. LIST COMPREHENSION (Bônus!) ---
print("\n=== LIST COMPREHENSION ===")

# Criar lista dos quadrados de 1 a 10
quadrados = [x**2 for x in range(1, 11)]
print(f"Quadrados de 1-10: {quadrados}")

# Filtrar apenas números pares
pares = [x for x in range(1, 21) if x % 2 == 0]
print(f"Pares de 1-20: {pares}")

# Converter para maiúsculas
palavras = ["python", "java", "javascript"]
maiusculas = [palavra.upper() for palavra in palavras]
print(f"Maiúsculas: {maiusculas}")