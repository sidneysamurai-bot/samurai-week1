# ====================================================
# FICHEIRO: calcular_imc.py
# AUTOR: Samurai Sidney Praia
# DATA: 8 Fevereiro 2026
# DESCRIÇÃO: Calculo do IMC (Índice de Massa Corporal)
# ====================================================
print("\n=== Cálculo do IMC ===")
peso = float(input("\nQual é o seu peso em Kg?: "))
altura = float(input("Qual é a sua altura em metros?: "))

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc

def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidade"

meu_imc = calcular_imc(peso, altura)
classificacao = classificar_imc(meu_imc)
print(f"\nIMC: {meu_imc:.1f} - {classificacao}") 
