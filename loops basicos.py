Python 3.14.2 (v3.14.2:df793163d58, Dec  5 2025, 12:18:06) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
# ============================================
# FICHEIRO: loops.py
# TEMA: Loops for e while
# ============================================

# --- 1. LOOP FOR BÁSICO ---
print("--- Números 1 a 10 ---")
for i in range(1, 11):
    print(i)

# --- 2. SOMA DOS PRIMEIROS 100 NÚMEROS ---
soma = 0
for numero in range(1, 101):
    soma += numero
print(f"\nSoma de 1 a 100: {soma}")

# --- 3. LOOP WHILE - CONTA REGRESSIVA ---
print("\n--- Conta Regressiva ---")
contador = 10
while contador > 0:
    print(contador)
    contador -= 1
print("🚀 Lançamento!")

# --- 4. NÚMEROS PARES DE 1 A 20 ---
print("\n--- Números Pares (1-20) ---")
... for num in range(2, 21, 2):  # step de 2
...     print(num, end=" ")
... 
... # --- 5. TABUADA ---
... print("\n\n--- Tabuada do 7 ---")
... numero = 7
... for i in range(1, 11):
...     resultado = numero * i
...     print(f"{numero} x {i} = {resultado}")
... 
... # --- 6. LOOP COM BREAK ---
... print("\n--- Encontrar Primeiro Múltiplo de 13 ---")
... for n in range(1, 100):
...     if n % 13 == 0:
...         print(f"Primeiro múltiplo de 13: {n}")
...         break
... 
... # --- 7. LOOP COM CONTINUE ---
... print("\n--- Números Ímpares (1-20) ---")
... for n in range(1, 21):
...     if n % 2 == 0:  # Se for par, pular
...         continue
...     print(n, end=" ")
... 
... # --- 8. WHILE COM CONDIÇÃO ---
... print("\n\n--- Adivinhar Número ---")
... numero_secreto = 42
... tentativas = 0
... 
... while True:
...     palpite = int(input("\nAdivinhe o número (1-100): "))
...     tentativas += 1
...     
...     if palpite == numero_secreto:
...         print(f"✅ Acertou em {tentativas} tentativas!")
...         break
...     elif palpite < numero_secreto:
...         print("📈 Maior!")
...     else:
            print("Menor!")
