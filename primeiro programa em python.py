# ============================================
# FICHEIRO: variaveis.py
# TEMA: Tipos de dados e operações básicas
# ============================================

# --- 1. TIPOS DE DADOS ---
nome = "Sidney"            # String (texto)
idade = 25                 # Integer (número inteiro)
altura = 1.75              # Float (número decimal)
estudante = True           # Boolean (verdadeiro/falso)

print("--- Meus Dados ---")
print(f"Nome: {nome}")
print(f"Idade: {idade}")
print(f"Altura: {altura}m")
print(f"Estudante: {estudante}")

# --- 2. OPERAÇÕES MATEMÁTICAS ---
numero_a = 20
numero_b = 4

soma = numero_a + numero_b
subtracao = numero_a - numero_b
multiplicacao = numero_a * numero_b
divisao = numero_a / numero_b
resto = numero_a % numero_b      # Resto da divisão

print("\n--- Matemática ---")
print(f"{numero_a} + {numero_b} = {soma}")
print(f"{numero_a} - {numero_b} = {subtracao}")
print(f"{numero_a} * {numero_b} = {multiplicacao}")
print(f"{numero_a} / {numero_b} = {divisao}")
print(f"{numero_a} % {numero_b} = {resto}")

# --- 3. TEXTO (STRINGS) ---
primeiro_nome = "Sidney"
ultimo_nome = "Evangelista"
nome_completo = primeiro_nome + " " + ultimo_nome
comprimento = len(nome_completo)

print("\n--- Texto ---")
print(f"Nome completo: {nome_completo}")
print(f"Caracteres: {comprimento}")
print(f"Em maiúsculas: {nome_completo.upper()}")
print(f"Em minúsculas: {nome_completo.lower()}")
