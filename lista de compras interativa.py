# ============================================
# EXERCÍCIO 1: Lista de Compras
# AUTOR: Samurai Praia
# DATA: 11 Fevereiro 2026
# TEMA: Listas em Python - Interatividade
# ============================================

compras = []

print("\n=== LISTA DE COMPRAS ===")
print("Comandos: 'add' = adicionar, 'ver' = mostrar, 'remove' = remover, 'sair' = terminar")

while True:
    comando = input("\nO que deseja fazer? ").lower()
    
    if comando == "add":
        item = input("Item a adicionar: ")
        compras.append(item)
        print(f"✅ '{item}' adicionado!")
        
    elif comando == "ver":
        if len(compras) == 0:
            print("❌ Lista vazia!")
        else:
            print("\n📋 Sua lista de compras:")
            for i, item in enumerate(compras, 1):
                print(f"  {i}. {item}")
                
    elif comando == "remove":
        item = input("Item a remover: ")
        if item in compras:
            compras.remove(item)
            print(f"✅ '{item}' removido!")
        else:
            print(f"❌ '{item}' não está na lista!")
            
    elif comando == "sair":
        print(f"\n👋 Saindo... Você tem {len(compras)} itens na lista.")
        break
        
    else:
        print("❌ Comando inválido!")