# ============================================
# FICHEIRO: dicionarios.py
# AUTOR: Samurai Praia
# DATA: 12 Fevereiro 2025
# TEMA: Dicionários em Python - Fundamentos
# ============================================

# --- 1. CRIAR DICIONÁRIOS ---
print("=== 1. CRIAR DICIONÁRIOS ===\n")

# Dicionário simples
pessoa = {
    "nome": "Sidney",
    "idade": 25,
    "cidade": "Benguela",
    "profissao": "Software Developer"
}

print(f"Pessoa: {pessoa}")

# Dicionário vazio
vazio = {}
print(f"Vazio: {vazio}")

# Dicionário com tipos mistos
dados = {
    "texto": "Python",
    "numero": 42,
    "decimal": 3.14,
    "booleano": True,
    "lista": [1, 2, 3]
}
print(f"Dados mistos: {dados}")

# --- 2. ACESSAR VALORES ---
print("\n=== 2. ACESSAR VALORES ===\n")

print(f"Nome: {pessoa['nome']}")
print(f"Idade: {pessoa['idade']}")
print(f"Cidade: {pessoa['cidade']}")

# Método get (mais seguro - não dá erro se chave não existir)
print(f"Profissão: {pessoa.get('profissao')}")
print(f"Email (não existe): {pessoa.get('email')}")  # Retorna None
print(f"Email com padrão: {pessoa.get('email', 'Não informado')}")

# --- 3. ADICIONAR E MODIFICAR ---
print("\n=== 3. ADICIONAR E MODIFICAR ===\n")

print(f"Original: {pessoa}")

# Adicionar nova chave
pessoa["email"] = "sidney@email.com"
print(f"Após adicionar email: {pessoa}")

# Modificar valor existente
pessoa["idade"] = 26
print(f"Após modificar idade: {pessoa}")

# Adicionar múltiplas chaves
pessoa["telefone"] = "+244 928 006 667"
pessoa["pais"] = "Angola"
print(f"Após adicionar várias: {pessoa}")

# --- 4. REMOVER ELEMENTOS ---
print("\n=== 4. REMOVER ELEMENTOS ===\n")

print(f"Antes: {pessoa}")

# pop - remove e retorna o valor
telefone = pessoa.pop("telefone")
print(f"Telefone removido: {telefone}")
print(f"Após pop: {pessoa}")

# del - remove chave
del pessoa["pais"]
print(f"Após del: {pessoa}")

# clear - limpa tudo
temp = {"a": 1, "b": 2}
print(f"Temp antes: {temp}")
temp.clear()
print(f"Temp após clear: {temp}")

# --- 5. VERIFICAR EXISTÊNCIA ---
print("\n=== 5. VERIFICAR EXISTÊNCIA ===\n")

print(f"'nome' existe? {'nome' in pessoa}")
print(f"'telefone' existe? {'telefone' in pessoa}")

if "email" in pessoa:
    print(f"Email cadastrado: {pessoa['email']}")
else:
    print("Email não cadastrado!")

# --- 6. CHAVES, VALORES, ITENS ---
print("\n=== 6. CHAVES, VALORES, ITENS ===\n")

produto = {
    "nome": "Notebook",
    "preco": 3500,
    "marca": "Dell",
    "estoque": 15
}

print(f"Produto: {produto}\n")

# Apenas chaves
print(f"Chaves: {list(produto.keys())}")

# Apenas valores
print(f"Valores: {list(produto.values())}")

# Pares chave-valor
print(f"Itens: {list(produto.items())}")

# --- 7. ITERAR SOBRE DICIONÁRIOS ---
print("\n=== 7. ITERAR SOBRE DICIONÁRIOS ===\n")

print("📋 Dados da Pessoa:")
for chave, valor in pessoa.items():
    print(f"  {chave}: {valor}")

print("\n📦 Dados do Produto:")
for chave in produto.keys():
    print(f"  {chave} = {produto[chave]}")

# --- 8. TAMANHO E FUNÇÕES ---
print("\n=== 8. TAMANHO E FUNÇÕES ===\n")

print(f"Quantidade de itens em pessoa: {len(pessoa)}")
print(f"Quantidade de itens em produto: {len(produto)}")

# --- 9. COPIAR DICIONÁRIOS ---
print("\n=== 9. COPIAR DICIONÁRIOS ===\n")

original = {"a": 1, "b": 2}
copia = original.copy()

copia["c"] = 3
print(f"Original: {original}")
print(f"Cópia: {copia}")

# --- 10. DICIONÁRIOS ANINHADOS ---
print("\n=== 10. DICIONÁRIOS ANINHADOS ===\n")

empresa = {
    "nome": "Tech Solutions",
    "fundacao": 2020,
    "funcionarios": {
        "gerente": {
            "nome": "Ana Silva",
            "salario": 5000
        },
        "desenvolvedor": {
            "nome": "Sidney Evangelista",
            "salario": 3500
        }
    },
    "localizacao": {
        "cidade": "Benguela",
        "pais": "Angola"
    }
}

print(f"Nome empresa: {empresa['nome']}")
print(f"Nome do gerente: {empresa['funcionarios']['gerente']['nome']}")
print(f"Salário dev: {empresa['funcionarios']['desenvolvedor']['salario']}")
print(f"Cidade: {empresa['localizacao']['cidade']}")

# --- 11. MÉTODOS ÚTEIS ---
print("\n=== 11. MÉTODOS ÚTEIS ===\n")

config = {
    "modo": "escuro",
    "idioma": "pt",
    "notificacoes": True
}

# update - atualizar múltiplas chaves
config.update({"idioma": "en", "som": True})
print(f"Após update: {config}")

# setdefault - define valor se chave não existir
config.setdefault("volume", 50)
print(f"Após setdefault: {config}")

# --- 12. DICIONÁRIO COMPREHENSION ---
print("\n=== 12. DICIONÁRIO COMPREHENSION ===\n")

# Quadrados de números
quadrados = {x: x**2 for x in range(1, 6)}
print(f"Quadrados: {quadrados}")

# Inverter chave-valor
original_dict = {"a": 1, "b": 2, "c": 3}
invertido = {valor: chave for chave, valor in original_dict.items()}
print(f"Original: {original_dict}")
print(f"Invertido: {invertido}")

# Filtrar
notas = {"Ana": 85, "Bruno": 92, "Carlos": 78, "Diana": 95}
aprovados = {nome: nota for nome, nota in notas.items() if nota >= 80}
print(f"Notas: {notas}")
print(f"Aprovados (≥80): {aprovados}")

print("\n" + "="*50)
print("✅ DICIONÁRIOS COMPLETO!")
print("="*50)