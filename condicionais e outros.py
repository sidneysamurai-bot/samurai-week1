Python 3.14.2 (v3.14.2:df793163d58, Dec  5 2025, 12:18:06) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> # ============================================
... # FICHEIRO: condicionais.py
... # TEMA: if / elif / else
... # ============================================
... 
... # --- 1. EXEMPLO BÁSICO ---
... idade = int(input("Qual a sua idade? "))
... 
... if idade >= 18:
...     print("Você é adulto ✅")
... elif idade >= 13:
...     print("Você é adolescente 🧑")
... else:
...     print("Você é criança 👦")
... 
... # --- 2. CLASSIFICAR NOTA ---
... nota = int(input("\nQual a sua nota (0-100)? "))
... 
... if nota >= 90:
...     classificacao = "Excelente 🏆"
... elif nota >= 75:
...     classificacao = "Muito Bem 👍"
... elif nota >= 60:
...     classificacao = "Bem ✅"
... elif nota >= 40:
...     classificacao = "Suficiente 😊"
... else:
...     classificacao = "Insuficiente ❌"
... 
... print(f"Nota: {nota} → {classificacao}")
... 
... # --- 3. CALCULADORA BÁSICA ---
... print("\n--- CALCULADORA ---")
... numero1 = float(input("Primeiro número: "))
... numero2 = float(input("Segundo número: "))
... 
... print("Operações: +  -  *  /")
operacao = input("Escolha a operação: ")

if operacao == "+":
    resultado = numero1 + numero2
elif operacao == "-":
    resultado = numero1 - numero2
elif operacao == "*":
    resultado = numero1 * numero2
elif operacao == "/":
    if numero2 == 0:
        print("❌ Erro: não pode dividir por zero!")
        resultado = None
    else:
        resultado = numero1 / numero2
else:
    print("❌ Operação inválida!")
    resultado = None

if resultado is not None:
