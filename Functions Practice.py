# ============================================
# FICHEIRO: funcoes.py
# TEMA: Criar e usar funções
# ============================================

# --- 1. FUNCÕES SIMPLES SEM PARÁMETROS ---
def saudar():
    print("\nOlá! Bem-vindo ao Samurai Programming!")

# Chamar a função
saudar()
saudar()  # Pode chamar várias vezes!\

# --- 2. FUNÇÃO COM PARÁMETRO ---
def saudar_pessoa(nome):
    print(f"\nOlá, {nome}! Como estás?")

saudar_pessoa("Sidney")
saudar_pessoa("Ivana")
saudar_pessoa("Issamara")
saudar_pessoa("Juninho")

# --- 3. FUNÇÃO COM MÚTIPLOS PARÁMETROS ---
def apresentar(nome, idade, cidade):
    print(f"\nMeu nome é {nome}, tenho {idade} anos e sou de {cidade}.")

apresentar("Sidney", 36, "Lubango")
apresentar("Ivana", 30, "Lobito")
apresentar("Issamara", 25, "Huambo")
apresentar("Juninho", 20, "Benguela")

# --- 4. FUNÇÃO COM RETURN ---
def somar(a, b):
    resultado = a + b
    return resultado

total = somar(10, 5)
print(f"\n10 + 5 = {total}")

# Pode usar direto no print
print(f"\n20 + 30 = {somar(20, 30)}")

# --- 5. MÚLTIPLAS OPERAÇÕES ---
def calcular(num1, num2):
    soma = num1 + num2
    subtracao = num1 - num2
    multiplicacao = num1 * num2
    divisao = num1 / num2
    return soma, subtracao, multiplicacao, divisao

s, sub, m, d = calcular(20, 4)
print(f"\nResultados de 20 e 4:")
print(f"Soma: {s}")
print(f"Subtração: {sub}")
print(f"Multiplicação: {m}")
print(f"Divisão: {d}")

# --- 6. FUNÇÃO COM PARÁMETRO PADRÃO ---
def saudar_com_mensagem(nome, mensagem = "\nOlá"):
    print(f"{mensagem}, {nome}!")

saudar_com_mensagem("Samurai")  # Usa "Olá"
saudar_com_mensagem("Samurai", "Bom dia")  # Usa "Bom dia"

# --- 7. FUNÇÃO QUE USA OUTRA FUNÇÃO ---
def quadrado(numero):
    return numero ** 2

def soma_quadrados(a, b):
    quad_a = quadrado(a)
    quad_b = quadrado(b)
    return quad_a + quad_b
resultado = soma_quadrados(3, 4)
print(f"\n3² + 4² = {resultado}")

# --- 8. FUNÇÃO PRÁTICA: VERIFICAR PAR/ÍMPAR ---
def eh_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False

print(f"\n10 é par? {eh_par(10)}")
print(f"7 é par? {eh_par(7)}")

# --- 9. FUNÇÃO: CALCULAR MÉDIA ---\
def calcular_media(nota1, nota2, nota3):
    media = (nota1 + nota2 + nota3) / 3
    return media

media_final = calcular_media(85, 90, 78)
print(f"\nMédia das notas: {media_final:.2f}")

# --- 10. FUNÇÃO: CONVERTER TEMPERATURA ---
def celsius_para_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

def fahrenheit_para_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius

temp_c = 25
temp_f = celsius_para_fahrenheit(temp_c)
print(f"\n{temp_c}°C = {temp_f}°F")

temp_f2 = 77
temp_c2 = fahrenheit_para_celsius(temp_f2)
print(f"\n{temp_f2}°F = {temp_c2:.1f}°C")

# git add funcoes.py
# git commit -m "Dia 3 - Funções básicas e avançadas"