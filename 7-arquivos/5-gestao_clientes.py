from dataclasses import dataclass
import os
os.system('cls')
#classe para receber os dados
@dataclass
class Cliente:
    nome:str
    email:str
    telefone:str
ARQUIVO='gestao_cliente.csv'
#funçao salvar cliente
def salvar_cliente():
    print("== Cadastrar Cliente ==")
    try:
        cadastrar=Cliente(
        nome=input('digite seu nome:'),
                        email=input("digite seu email:"),
                        telefone=input("digite seu numero de telefone:")
    )
    except ValueError:
        print("algum dado informado nao esta correto tente novamente")
    with open (ARQUIVO,'a') as arquivo_clientes:
        arquivo_clientes.write(f'{cadastrar.nome},{cadastrar.email},{cadastrar.telefone}')
    print("cliente cadastrado com sucesso!")
#funçao acessar dados do cliente no arquivivo_gesta_Clientes.csv
def mostrar_todos_clientes():
    try:
        print("== Mostrar Todos Os Clientes= =")
        lista_clientes=[]
        with open(ARQUIVO,'r') as arquivo_clientes:
            for linha in arquivo_clientes:
                nome,email,telefone=linha.strip().split(',')
                lista_clientes.append(Cliente(nome,email,telefone))

        for cliente in lista_clientes:
            print(f'Nome:{cliente.nome}')
            print(f'E-mail:{cliente.email}')
            print(f'Telefone:{cliente.telefone}')
            print("===============================")
    except FileNotFoundError:
        print("Arquivo nao encontrado")

while True:
    print('''
=== Gestao De Clientes ===
1-Cadastrar Cliente
2-Exibir Todos os Clientes
3-Sair''')

    opcao=int(input("digite a opçao que deseja:"))

    match opcao:
        case 1:
            salvar_cliente()
        case 2:
            mostrar_todos_clientes()
        case 3:
            exit()
        case _:
            print("opçao invalida tente novamente")
    input('pressione ENTER para continuar!')
    os.system("cls")