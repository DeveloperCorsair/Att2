# Importando as funções dos CRUDs
from colecoes.usuario import (
    create_usuario,
    read_usuario,
    update_usuario,
    delete_usuario
)
from colecoes.produto import (
    create_produto,
    read_produto,
    update_produto,
    delete_usuario
)
from colecoes.vendedor import (
    create_vendedor,
    read_vendedor,
    update_vendedor,
    delete_vendedor
)
from colecoes.compra import (
    create_compra,
    read_compra,
    update_compra,
    delete_vendedor
)

# Menu principal
while True:
    print("\n========== MENU PRINCIPAL ==========")
    print("1 - CRUD Usuário")
    print("2 - CRUD Vendedor")
    print("3 - CRUD Produto")
    print("4 - CRUD Compra")
    print("5 - CRUD Favorito")
    print("S - Sair")

    key = input("Digite a opção desejada?").upper()

    if (key == '1'):
        while True:
            print("Menu do Usuário")
            print("1 - Create Usuário")
            print("2 - Read Usuário")
            print("3 - Update Usuário")
            print("4 - Delete Usuário")
            print("V - Voltar")

            sub = input("Digite a opção desejada?").upper()

            if (sub == '1'):
                create_usuario()
                
            elif (sub == '2'):
                nome = input("Read usuário, deseja algum nome especifico? ")
                read_usuario(nome)
            
            elif (sub == '3'):
                nome = input("Nome do usuário que deseja atualizar? ")
                update_usuario(nome)

            elif (sub == '4'):
                nome = input("Nome do usuário: ")
                sobrenome = input("Sobrenome do usuário: ")
                delete_usuario(nome, sobrenome)

            elif (sub == 'V'):
                break

            else:
                print('Opção inválida')
                
    elif (key == '2'):
        print("Menu do Vendedor")

        if (key == '1'):
            while True:
                print("Menu do Usuário")
                print("1 - Create Usuário")
                print("2 - Read Usuário")
                print("3 - Update Usuário")
                print("4 - Delete Usuário")
                print("V - Voltar")
        
                sub = input("Digite a opção desejada?").upper()
        
                if (sub == '1'):
                    create_usuario()
        
                elif (sub == '2'):
                    nome = input("Read usuário, deseja algum nome especifico? ")
                    read_usuario(nome)
        
                elif (sub == '3'):
                    nome = input("Nome do usuário que deseja atualizar? ")
                    update_usuario(nome)
        
                elif (sub == '4'):
                    nome = input("Nome do usuário: ")
                    sobrenome = input("Sobrenome do usuário: ")
                    delete_usuario(nome, sobrenome)
        
                elif (sub == 'V'):
                    break
        
                else:
                    print('Opção inválida')

    elif (key == '3'):
            print("Menu do Produto")
            print("1-Create Produto")
            print("2-Read Produto")
            print("3-Update Produto")
            print("4-Delete Produto")
            sub = input("Digite a opção desejada? (V para voltar) ")
            if (sub == '1'):
                print("Create produto")
                create_produto()
                
            elif (sub == '2'):
                nome = input("Read Produto, deseja algum nome especifico? ")
                read_produto(nome)
            
            elif (sub == '3'):
                nome = input("Update Produto, deseja algum nome especifico? ")
                """ valor_unitario = input("Update Produto, deseja algum valor_unitario especifico? ")
                descricao = input("Update Produto, deseja algum descricao especifico? ")
                marca = input("Update Produto, deseja algum marca especifico? ")
                instrucao = input("Update Produto, deseja algum instrucao especifico? ")
                categoria = input("Update Produto, deseja algum categoria especifico? ")
                estoque = input("Update Produto, deseja algum estoque especifico? ") """
                update_produto(nome)
    
            elif (sub == '4'):
                print("delete produto")
                nome = input("Nome a ser deletado: ")
                delete_produto(id, nome)
