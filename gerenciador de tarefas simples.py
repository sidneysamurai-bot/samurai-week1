# ============================================
# EXERCÍCIO 3: Gerenciador de Tarefas
# AUTOR: Samurai Praia
# DATA: 11 Fevereiro 2026
# TEMA: Listas em Python - Interatividade
# ============================================

tarefas = []

print("\n=== GERENCIADOR DE TAREFAS ===")

while True:
    print("\n--- MENU ---")
    print("1. Adicionar tarefa")
    print("2. Ver todas as tarefas")
    print("3. Marcar como concluída")
    print("4. Remover tarefa")
    print("0. Sair")
    
    opcao = input("\nEscolha: ")
    
    if opcao == "1":
        tarefa = input("Nova tarefa: ")
        tarefas.append({"nome": tarefa, "concluida": False})
        print("✅ Tarefa adicionada!")
        
    elif opcao == "2":
        if len(tarefas) == 0:
            print("📋 Nenhuma tarefa cadastrada!")
        else:
            print("\n📋 Suas tarefas:")
            for i, tarefa in enumerate(tarefas, 1):
                status = "✅" if tarefa["concluida"] else "❌"
                print(f"{i}. {status} {tarefa['nome']}")
                
    elif opcao == "3":
        numero = int(input("Número da tarefa: "))
        if 0 < numero <= len(tarefas):
            tarefas[numero - 1]["concluida"] = True
            print("✅ Tarefa marcada como concluída!")
        else:
            print("❌ Número inválido!")
            
    elif opcao == "4":
        numero = int(input("Número da tarefa a remover: "))
        if 0 < numero <= len(tarefas):
            removida = tarefas.pop(numero - 1)
            print(f"✅ Tarefa '{removida['nome']}' removida!")
        else:
            print("❌ Número inválido!")
            
    elif opcao == "0":
        print("👋 Até logo!")
        break
        
    else:
        print("❌ Opção inválida!")