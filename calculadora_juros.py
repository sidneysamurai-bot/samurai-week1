# ============================================
# PROJECT: Interest Calculator
# AUTHOR: Samurai Sidney Praia
# DATE: February 5, 2026
# PROGRAM: Samurai Software Engineer - Week 1
# 
# DESCRIPTION: 
# Professional calculator for simple and compound 
# interest with input validation and comparison.
# 
# FEATURES:
# - Simple interest: J = C × i × t
# - Compound interest: M = C × (1+i)^t
# - Compare both methods side-by-side
# - Validate user input
# - Format currency output
# - Interactive menu system
# ============================================
def juros_simples(capital, taxa, tempo):
    """
    Calcula juros simples
    Fórmula: J = C x i x t
    
    Parâmetros:
    - capital: valor inicial
    - taxa: taxa de juros (em %)
    - tempo: período (em anos)
    
    Retorna: (juros, montante_final)
    """
    juros = capital * (taxa / 100) * tempo
    montante_final = capital + juros
    return juros, montante_final

def juros_compostos(capital, taxa, tempo):
    """
    Calcula juros compostos
    Fórmula: M = C x (1 + i)^t
    
    Parâmetros:
    - capital: valor inicial
    - taxa: taxa de juros (em %)
    - tempo: período (em anos)
    
    Retorna: (juros, montante_final)
    """
    montante_final = capital * ((1 + (taxa / 100)) ** tempo)
    juros = montante_final - capital
    return juros, montante_final

def exibir_resultados(tipo, capital, taxa, tempo, juros, montante_final):
# Exibe os resultados formatados 
    print("\n" + "=" * 50)
    print(f"Resultado: {tipo}")
    print("=" * 50)
    print(f"Capital Inicial: ${capital:,.2f}")
    print(f"Taxa de Juros: {taxa:.2f}% ao ano")
    print(f"Tempo: {tempo} anos")
    print(f"Juros: ${juros:,.2f}")
    print(f"Montante Final: ${montante_final:,.2f}")
    print("=" * 50 + "\n")

def menu_principal():
    # Menu interativo da calculadora
    print("\n" + "=" * 50)
    print("Calculadora de Juros - Samurai Program")
    print("=" * 50)
    print("1. Calcular Juros Simples")
    print("2. Calcular Juros Compostos")
    print("3. Comparar Ambos")
    print("0. Sair")
    print("=" * 50)

    opcao = input("\nEscolha uma opção: ")
    return opcao

def obter_dados():
    # Função para obter dados do usuário
    print("\nDigite os dados para o cálculo: ")
    while True:
        try:
            capital = float(input("Digite o capital inicial (ex. 10000.00): $"))
            if capital <= 0:
                print("ERRO! O capital deve ser maior que zero. Por favor, tente novamente.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, insira um número válido.")
            continue
    while True:
        try:
            taxa = float(input("Digite a taxa de juros anual (ex 5 para 5%): "))
            if taxa < 0:
                print("ERRO! A taxa de juros deve ser maior que zero. Por favor, tente novamente.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, insira um número válido.")
            continue
    while True:        
        try:
            tempo = int(input("Digite o tempo em anos (ex 4 para 4 anos): "))
            if tempo < 0:
                print("ERRO! O período deve ser maior que zero. Por favor, tente novamente.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, insira um número válido.")

    return capital, taxa, tempo

def main():
    # Função principal do programa
    while True:
        opcao = menu_principal()
        if opcao == '0':
            print("Obrigado por usar a Calculadora de Juros.")
            print("Até a próxima! Continue no Samurai Program")
            break
        elif opcao == '1':
            # Calcular juros simples
            capital, taxa, tempo = obter_dados()
            juros, montante_final = juros_simples(capital, taxa, tempo)
            exibir_resultados("Juros Simples", capital, taxa, tempo, juros, montante_final)

        elif opcao == '2':
            # Calcular juros compostos
            capital, taxa, tempo = obter_dados()
            juros, montante_final = juros_compostos(capital, taxa, tempo)
            exibir_resultados("Juros Compostos", capital, taxa, tempo, juros, montante_final)

        elif opcao == '3':
            # Comparar ambos
            capital, taxa, tempo = obter_dados()
            juros_simp, montante_simp = juros_simples(capital, taxa, tempo)
            juros_comp, montante_comp = juros_compostos(capital, taxa, tempo)
            exibir_resultados("Juros Simples", capital, taxa, tempo, juros_simp, montante_simp)
            exibir_resultados("Juros Compostos", capital, taxa, tempo, juros_comp, montante_comp)
            # Exibir comparação detalhada
            diferenca_juros = juros_comp - juros_simp
            diferenca_montante = montante_comp - montante_simp
            print("\n" + "=" * 50)
            print("\nComparação entre Juros Simples e Compostos:")
            print("=" * 50)
            print(f"Diferença: ${diferenca_montante:,.2f}")
            if diferenca_montante > 0:
                percentual = (diferenca_montante / montante_simp) * 100 if montante_simp != 0 else 0
                print(f"Juros Compostos rendem ${percentual:,.2f} a mais que Juros Simples.")
            print(f"Tempo: {tempo} anos")
            print("-" * 50)
            print(f"Juros Simples: ${juros_simp:,.2f} | Montante Final: ${montante_simp:,.2f}")
            print(f"Juros Compostos: ${juros_comp:,.2f} | Montante Final: ${montante_comp:,.2f}")
            print("=" * 50 + "\n")
        elif opcao == '0':
            print("Obrigado por usar a Calculadora de Juros. Até a próxima!")
            break
        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")

        # Pergunta se o usuário deseja realizar outro cálculo
        continuar = input("Deseja realizar outro cálculo? (s/n): ").lower()
        if continuar != 's':
            print("Obrigado por usar a Calculadora de Juros. Até a próxima!")
            break

if __name__ == "__main__":
    main()