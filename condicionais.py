# ======================================
# Ficheiro: condicionais.py
# Tema: if / elif / else
# ======================================

# --- 1. Exemplo básico ---
idade = int(input("qual é a sua idade? "))

if idade >= 18:
    print("você é adulto")
elif idade >= 13:
    print("você é adolescente")
else:
    print("você é criança")


# --- 2. CLASSIFICAR NOTA ---

if True:
   nota = float(input("Insira a sua nota (0-100): "))

    if nota < 0 or nota > 100:
        print("Nota inválida. Por favor, insira uma nota entre 0 e 100")
    elif nota >= 90:
        classificacao = "Excelente"
    elif nota >= 75:
        classificacao = "Muito bem"
    elif nota >= 60:
        classificacao = "Bem"
    elif nota >= 50:
        classificacao = "Suficiente"
    else:
        classificacao = "Insuficiente"

print(f"Nota: {nota} → {classificacao}")


# --- 3. Calculadora básica ---

print("\n --- Calculadora ---")
numero1 = float(input("Insira o primeiro número: "))
numero2 = float(input("Insira o segundo número: "))
print("Operações disponíveis: +, -, *, /")
operacao = input("Escolha uma operação: ")
if operacao == "+":
    resultado = numero1 + numero2
elif operacao == "-":
    resultado = numero1 - numero2
elif operacao == "*":
    resultado = numero1 * numero2
elif operacao == "/":
    if numero2 == 0:
        print("Erro: Divisão por zero não é permitida.")
        resultado = "None"
    else:
        resultado = numero1 / numero2
else: 
    print("Operação inválida!")      
    resultado = "None"  
if resultado is not "None":
    print(f"\n Resultado: {numero1} {operacao} {numero2} = {resultado}")
