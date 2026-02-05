Python 3.14.2 (v3.14.2:df793163d58, Dec  5 2025, 12:18:06) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> 
>>> # ============================================
... # FICHEIRO: loops_avancados.py
... # TEMA: Loops com range(), step, e aninhados
... # ============================================
... 
... # --- 1. LOOP COM RANGE() ---
... print("--- Números 0 a 9 ---")
... for i in range(10):  # De 0 a 9
...     print(i, end=" ")
... 
... print("\n\n--- Números 5 a 15 ---")
... for i in range(5, 16):  # De 5 a 15
...     print(i, end=" ")
... 
... # --- 2. LOOP COM STEP (INTERVALOS) ---
... print("\n\n--- Números Pares (0-20) ---")
... for i in range(0, 21, 2):  # Step de 2
...     print(i, end=" ")
... 
... print("\n\n--- Números Ímpares (1-19) ---")
... for i in range(1, 20, 2):  # Step de 2, começando em 1
...     print(i, end=" ")
... 
... print("\n\n--- Contagem Regressiva (10-0) ---")
... for i in range(10, -1, -1):  # Step negativo
...     print(i, end=" ")
... 
... # --- 3. LOOP WHILE COM CONDIÇÃO ---
... print("\n\n--- Duplicar até 1000 ---")
... numero = 1
... while numero < 1000:
...     print(numero, end=" ")
...     numero *= 2  # Duplicar
... 
... # --- 4. LOOPS ANINHADOS - TABUADA COMPLETA ---
... print("\n\n--- TABUADA COMPLETA (1 a 10) ---")
for i in range(1, 11):
    print(f"\n🔢 Tabuada do {i}:")
    for j in range(1, 11):
        resultado = i * j
        print(f"  {i} x {j} = {resultado}")

# --- 5. PADRÃO DE ASTERISCOS ---
print("\n--- Quadrado 5x5 ---")
for linha in range(5):
    for coluna in range(5):
        print("*", end=" ")
    print()  # Nova linha

# --- 6. TRIÂNGULO DE ASTERISCOS ---
print("\n--- Triângulo ---")
for i in range(1, 6):
    print("*" * i)

# --- 7. ENCONTRAR NÚMEROS PERFEITOS ---
print("\n--- Números Perfeitos até 30 ---")
for num in range(1, 31):
    soma_divisores = 0
    for i in range(1, num):
        if num % i == 0:
            soma_divisores += i
    
    if soma_divisores == num:
        print(f"{num} é perfeito!")

# --- 8. LOOP COM BREAK E CONTINUE ---
print("\n--- Primeiros 5 Múltiplos de 7 ---")
contador = 0
numero = 0

while True:
    numero += 1
    
    if numero % 7 != 0:
        continue  # Pular se não for múltiplo de 7
    
    print(numero, end=" ")
    contador += 1
    
    if contador == 5:
