# Importando as funções dos CRUDs
from colecoes.usuario import (
    create_usuario,
    read_usuario,
    update_usuario,
    delete_usuario,
    adicionar_favoritos,
    listar_favoritos,
    remover_favoritos
)
from colecoes.produto import (
    create_produto,
    read_produto,
    update_produto,
    delete_produto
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
    delete_compra
)

# Menu principal
while True:
    print("\n MENU PRINCIPAL ")
    print("1 - CRUD Usuário")
    print("2 - CRUD Vendedor")
    print("3 - CRUD Produto")
    print("4 - CRUD Compra")
    print("5 - CRUD Favorito")
    print("S - Sair")

    key = input("Digite a opção desejada? \n").upper()

    # USUÁRIO
    if (key == '1'):
        while True:
            print("\n Menu do Usuário ")
            print("1 - Create Usuário")
            print("2 - Read Usuário")
            print("3 - Update Usuário")
            print("4 - Delete Usuário")
            print("V - Voltar")

            sub = input("Digite a opção desejada? \n").upper()

            if (sub == '1'):
                create_usuario()
                
            elif (sub == '2'):
                nome = input("Read usuário, deseja algum nome especifico? ")
                read_usuario(nome)
            
            elif (sub == '3'):
                id = input("ID do usuário que deseja atualizar: ")
                update_usuario(id)

            elif (sub == '4'):
                id = input("ID do usuário que deseja deletar: ")
                delete_usuario(id)

            elif (sub == 'V'):
                break

            else:
                print('Opção inválida')

    # VENDEDOR
    elif (key == '2'):
        while True:
            print("\n Menu do Vendedor ")
            print("1 - Create Vendedor")
            print("2 - Read Vendedor")
            print("3 - Update Vendedor")
            print("4 - Delete Vendedor")
            print("V - Voltar")
    
            sub = input("Digite a opção desejada? \n").upper()
    
            if (sub == '1'):
                create_vendedor()
    
            elif (sub == '2'):
                nome = input("Read vendedor, deseja algum nome especifico? ")
                read_vendedor(nome)
    
            elif (sub == '3'):
                id = input("ID do vendedor que deseja atualizar: ")
                update_vendedor(id)
    
            elif (sub == '4'):
                id = input("ID do vendedor que deseja deletar: ")
                delete_vendedor(id)
    
            elif (sub == 'V'):
                break
    
            else:
                print('Opção inválida')

    # PRODUTO
    elif (key == '3'):
            while True:
                print("\n Menu do Produto ")
                print("1 - Create Produto")
                print("2 - Read Produto")
                print("3 - Update Produto")
                print("4 - Delete Produto")
                print("V - Voltar")

                sub = input("Digite a opção desejada? \n").upper()
                
                if (sub == '1'):
                    create_produto()
                    
                elif (sub == '2'):
                    nome = input("Read produto, deseja algum nome especifico? ")
                    read_produto(nome)
                
                elif (sub == '3'):
                    id = input("ID do produto que deseja atualizar: ")
                    update_produto(id)
        
                elif (sub == '4'):
                    id = input("ID do produto que deseja deletar: ")
                    delete_produto(id)

                elif (sub == 'V'):
                    break

                else:
                    print("Opção inválida")

    # COMPRA
    elif (key == '4'):
            while True:
                print("\n Menu do Compra ")
                print("1 - Create Compra")
                print("2 - Read Compra")
                print("3 - Update Compra")
                print("4 - Delete Compra")
                print("V - Voltar")

                sub = input("Digite a opção desejada? \n").upper()

                if (sub == '1'):
                    create_compra()
                    
                elif (sub == '2'):
                    nome = input("Read compra, deseja algum nome especifico? ")
                    read_compra(nome)
                
                elif (sub == '3'):
                    id = input("ID do compra que deseja atualizar: ")
                    update_compra(id)
        
                elif (sub == '4'):
                    id = input("ID do compra que deseja deletar: ")
                    delete_compra(id)

                elif (sub == 'V'):
                    break

                else:
                    print("Opção inválida")

    # FAVORITOS
    elif (key == '5'):
        while True:
            print("\nMenu de favoritos")
            print("1 - Adicionar favorito")
            print("2 - Listar favorito")
            print("3 - Remover favorito")
            print("V - Voltar")

            sub = input("Escolha a opção desejada: ").upper()

            if (sub == '1'):
                usuario_id = input("ID do usuário: ")
                produto_id = input("ID do produto: ")
                adicionar_favoritos(usuario_id, produto_id)

            elif (sub == '2'):
                usuario_id = input("ID do usuário: ")
                listar_favoritos(usuario_id)

            elif (sub == '3'):
                usuario_id = input("ID do usuário: ")
                produto_id = input("ID do produto: ")
                remover_favoritos(usuario_id, produto_id)

            elif (sub == 'V'):
                break 

            else:
                print("Opção inválida!")


    # SAINDO DA APLICAÇÃO
    elif (key == 'S'):
        print("\n Encerrando a aplicação ")
        break

    else:
        print("\n Opção inválida")