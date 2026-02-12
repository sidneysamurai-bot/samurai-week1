# ============================================
# EXERCÍCIO: Agenda de Contatos
# AUTOR: Samurai Praia
# DATA: 12 Fevereiro 2025
# ============================================

agenda = {}

print("\n📱 === AGENDA DE CONTATOS ===")
print("\nComandos disponíveis:")
print("  'add' - Adicionar contato")
print("  'ver' - Ver todos os contatos")
print("  'buscar' - Buscar um contato")
print("  'editar' - Editar contato")
print("  'remover' - Remover contato")
print("  'sair' - Sair do programa")
print("="*45)

while True:
    comando = input("\n👉 O que deseja fazer? ").lower().strip()
    
    if comando == "add":
        nome = input("📝 Nome do contato: ").strip().title()
        if not nome:
            print("❌ Nome não pode estar vazio!")
            continue
        
        if nome in agenda:
            print(f"⚠️ {nome} já existe na agenda!")
            continuar = input("Deseja sobrescrever? (s/n): ")
            if continuar.lower() != 's':
                continue
        
        telefone = input("📞 Telefone: ").strip()
        email = input("📧 Email: ").strip()
        
        agenda[nome] = {
            "telefone": telefone,
            "email": email
        }
        print(f"✅ {nome} adicionado à agenda!")
    
    elif comando == "ver":
        if len(agenda) == 0:
            print("❌ Agenda vazia!")
        else:
            print(f"\n📋 SEUS CONTATOS ({len(agenda)} total):")
            print("-" * 50)
            for nome, dados in agenda.items():
                print(f"\n👤 {nome}")
                print(f"   📞 {dados['telefone']}")
                print(f"   📧 {dados['email']}")
            print("-" * 50)
    
    elif comando == "buscar":
        nome = input("🔍 Nome para buscar: ").strip().title()
        
        if nome in agenda:
            print(f"\n✅ Contato encontrado:")
            print(f"👤 {nome}")
            print(f"📞 {agenda[nome]['telefone']}")
            print(f"📧 {agenda[nome]['email']}")
        else:
            print(f"❌ {nome} não encontrado na agenda!")
    
    elif comando == "editar":
        nome = input("📝 Nome do contato a editar: ").strip().title()
        
        if nome not in agenda:
            print(f"❌ {nome} não existe na agenda!")
        else:
            print(f"\nDados atuais de {nome}:")
            print(f"📞 {agenda[nome]['telefone']}")
            print(f"📧 {agenda[nome]['email']}")
            
            print("\n(Deixe em branco para manter o valor atual)")
            novo_tel = input("📞 Novo telefone: ").strip()
            novo_email = input("📧 Novo email: ").strip()
            
            if novo_tel:
                agenda[nome]["telefone"] = novo_tel
            if novo_email:
                agenda[nome]["email"] = novo_email
            
            print(f"✅ {nome} atualizado!")
    
    elif comando == "remover":
        if len(agenda) == 0:
            print("❌ Agenda vazia!")
        else:
            nome = input("🗑️ Nome do contato a remover: ").strip().title()
            
            if nome in agenda:
                confirmacao = input(f"⚠️ Tem certeza que deseja remover {nome}? (s/n): ")
                if confirmacao.lower() == 's':
                    del agenda[nome]
                    print(f"✅ {nome} removido da agenda!")
                else:
                    print("❌ Operação cancelada.")
            else:
                print(f"❌ {nome} não encontrado!")
    
    elif comando == "sair":
        if len(agenda) > 0:
            print(f"\n📊 Você tem {len(agenda)} contatos salvos:")
            for nome in agenda.keys():
                print(f"  • {nome}")
        print("\n👋 Até logo!")
        break
    
    else:
        print("❌ Comando inválido! Use: add, ver, buscar, editar, remover, sair")