from bson import ObjectId
from config.database import db

colecao_usuario = db["usuario"]
colecao_produto = db["produto"]

# CRUD de USUÁRIO
def delete_usuario(id):
    myquery = {
        "_id": ObjectId(id)
        }
    
    documento = colecao_usuario.delete_one(myquery) # retorna um resultado com a quant. de documentos excluídos

    if documento.deleted_count > 0:
        print("Usuário deletado com sucesso!")
    else:
        print("Usuário não encontrado.")

def create_usuario():
    print("\nInserindo um novo usuário")
    nome = input("Nome: ")
    sobrenome = input("Sobrenome: ")
    cpf = input("CPF: ")
    favoritos = []
    key = input("Deseja cadastrar um novo endereço? (S/N) \n").upper()
    end = []
    while (key != 'N'):
        rua = input("Rua: ")
        num = input("Número: ")
        bairro = input("Bairro: ")
        cidade = input("Cidade: ")
        estado = input("Estado: ")
        cep = input("CEP: ")
        endereco = {        #isso nao eh json, isso é chave-valor, eh um obj
            "rua":rua,
            "num": num,
            "bairro": bairro,
            "cidade": cidade,
            "estado": estado,
            "cep": cep
        }
        end.append(endereco) #estou inserindo na lista
        key = input("Deseja cadastrar um novo endereço? (S/N) \n")
    documento = { 
            "nome": nome, 
            "sobrenome": sobrenome, 
            "cpf": cpf, 
            "end": end,
            "favoritos": favoritos
            }
    colecao = colecao_usuario.insert_one(documento)
    print("Documento inserido com ID ", colecao.inserted_id)

def read_usuario(nome): # lista todos os usuários ao ativar a função 
    print("Usuários existentes: ")

    if not nome:
        documento = colecao_usuario.find().sort("nome")
        for colecao in documento:
            print(colecao["nome"], colecao["cpf"])
    else:
        myquery = {"nome": nome}
        documento = colecao_usuario.find(myquery)
        
        for usuario in documento:
            print(usuario)

def update_usuario(id):
    # Procura o nome do usuário dentro da coleção
    myquery = {"_id": ObjectId(id)}
    documento = colecao_usuario.find_one(myquery)

    if documento is None:
        print("Usuário não encontrado")
        return
    
    print("Dados do usuário: ", documento)

    novos_dados = {}

    # Altera os dados do usuário
    nome = input("Mudar Nome: ")
    if nome:
        novos_dados["nome"] = nome

    sobrenome = input("Mudar Sobrenome: ")
    if len(sobrenome):
        novos_dados["sobrenome"] = sobrenome

    cpf = input("Mudar CPF: ")
    if len(cpf):
        novos_dados["cpf"] = cpf

    if novos_dados:
        colecao_usuario.update_one( 
        {"_id": ObjectId(id)},       # O _id do mongo é imutavél, então aqui estamos permitindo que o usuário
        {"$set": novos_dados}        # altere apenas as informações dele mesmo (documento)
        )
        print("Dados alterados com sucesso!")
    else:
        print("Nenhuma alteração foi realizada.")

def adicionar_favoritos(usuario_id, produto_id):
    usuario = colecao_usuario.find_one({"_id": ObjectId(usuario_id)})
    produto = colecao_produto.find_one({"_id": ObjectId(produto_id)})

    if usuario is None:
        print("Usuário não encontrado!")
        return

    if produto is None:
        print("Produto não encontrado!")
        return

    resultado = colecao_usuario.update_one(
        {"_id": ObjectId(usuario_id)},
        {"$addToSet": {"favoritos": ObjectId(produto_id)}} # Adiciona um elemento ao "[]", mas não permite duplicatas
    )

    if resultado.modified_count > 0:
        print("Produto adicionado aos favoritos!")
    else:
        print("Esse produto já está em favoritos.")

def listar_favoritos(usuario_id):
    usuario = colecao_usuario.find_one({"_id": ObjectId(usuario_id)})
    
    if usuario is None:
        print("Usuário não encontrado!")
        return

    favoritos = usuario.get("favoritos", [])

    if not favoritos:
        print("Esse usuário não possui favoritos.")
        return

    #Retorna os produtos favoritos do usuário
    print("\nProdutos favoritos: ")

    produtos = colecao_produto.find({"_id": {"$in": favoritos}}) # $in = vasculha elementos dentro de um array

    for produto in produtos:
        print(produto)

def remover_favoritos(usuario_id, produto_id):
    resultado = colecao_usuario.update_one(
        {"_id": ObjectId(usuario_id)},
        {"$pull": {"favoritos": ObjectId(produto_id)}} # $pull = remove um elemento específico da lista
    )

    if resultado.matched_count == 0:
        print("Usuário não encontrado.")
    elif resultado.matched_count > 0:
        print("Produto removido dos favoritos!")
    else:
        ("Esse produto não estava nos favoritos.")