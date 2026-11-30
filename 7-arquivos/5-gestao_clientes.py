from dataclasses import dataclass
import os
os.system('cls')

@dataclass
class Cliente:
    nome:str
    email:str
    telefone:str

def salvar_cliente():
    print("== Cadastrar Cliente ==")

def mostrar_todos_clientes():
    print("== Mostrar Todos Os Clientes= =")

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