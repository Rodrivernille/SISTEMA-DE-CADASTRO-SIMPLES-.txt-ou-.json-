import json
import os

ARQUIVO = "cadastros.json"

def carregar_dados():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    return []

def salvar_dados(dados):
    with open(ARQUIVO, "w") as f:
        json.dump(dados, f, indent=4)

def adicionar_cadastro():
    nome = input("Nome: ")
    idade = input("Idade: ")
    email = input("Email: ")

    dados = carregar_dados()
    dados.append({"nome": nome, "idade": idade, "email": email})
    salvar_dados(dados)
    print("Cadastro adicionado com sucesso!")

def listar_cadastros():
    dados = carregar_dados()
    if not dados:
        print("Nenhum cadastro encontrado.")
    else:
        print("\n=== Cadastros ===")
        for i, pessoa in enumerate(dados, start=1):
            print(f"{i}. Nome: {pessoa['nome']} | Idade: {pessoa['idade']} | Email: {pessoa['email']}")

def menu():
    while True:
        print("\n=== Sistema de Cadastro ===")
        print("1 - Adicionar cadastro")
        print("2 - Listar cadastros")
        print("3 - Sair")
        opc = input("Escolha: ")

        if opc == "1":
            adicionar_cadastro()
        elif opc == "2":
            listar_cadastros()
        elif opc == "3":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

menu()
