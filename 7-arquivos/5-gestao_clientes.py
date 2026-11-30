from dataclasses import dataclass
import os

os.system('cls')

@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str

ARQUIVO = 'gestao_cliente.csv'

def salvar_cliente():
    print("== Cadastrar Cliente ==")
    try:
        cadastrar = Cliente(
            nome=input('Digite seu nome: '),
            email=input("Digite seu email: "),
            telefone=input("Digite seu numero de telefone: ")
        )
        # O bloco de salvar fica dentro do try para não rodar se der erro antes
        with open(ARQUIVO, 'a', encoding='utf-8') as arquivo_clientes:
            arquivo_clientes.write(f'{cadastrar.nome},{cadastrar.email},{cadastrar.telefone}\n')
        print("Cliente cadastrado com sucesso!")
    except ValueError:
        print("Algum dado informado não está correto, tente novamente.")

def mostrar_todos_clientes():
    try:
        print("== Mostrar Todos Os Clientes ==")
        lista_clientes = []
        with open(ARQUIVO, 'r', encoding='utf-8') as arquivo_clientes:
            for linha in arquivo_clientes:
                if linha.strip():  # Ignora linhas em branco
                    nome, email, telefone = linha.strip().split(',')
                    lista_clientes.append(Cliente(nome, email, telefone))

        for cliente in lista_clientes:
            print(f'Nome: {cliente.nome}')
            print(f'E-mail: {cliente.email}')
            print(f'Telefone: {cliente.telefone}')
            print("===============================")
    except FileNotFoundError:
        print("Arquivo não encontrado.")

while True:
    print('''
=== Gestão De Clientes ===
1 - Cadastrar Cliente
2 - Exibir Todos os Clientes
3 - Sair''')

    try:
        opcao = int(input("Digite a opção que deseja: "))
        match opcao:
            case 1:
                salvar_cliente()
            case 2:
                mostrar_todos_clientes()
            case 3:
                exit()
            case _:
                print("Opção inválida, tente novamente.")
    except ValueError:
        print("Formato errado de resposta. Digite apenas números.")

    input('\nPressione ENTER para continuar!')
    os.system("cls")