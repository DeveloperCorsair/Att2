from bson import ObjectId
from config.database import db

colecao_vendedor = db["vendedor"]

# CRUD de VENDEDOR
def delete_vendedor(id):
    myquery = {
        "_id": ObjectId(id)
    }
    
    documento = colecao_vendedor.delete_one(myquery) # retorna um resultado com a quant. de documentos excluídos

    if documento.deleted_count > 0:
        print("Vendedor deletado com sucesso!")
    else:
        print("Vendedor não encontrado.")

def create_vendedor():
    print("\n Inserindo um novo vendedor.")
    nome = input("Nome: ")
    sobrenome = input("Sobrenome: ")
    cpf = input("CPF: ")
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
            }
    colecao = colecao_vendedor.insert_one(documento)
    print("Documento inserido com ID ", colecao.inserted_id)

def read_vendedor(nome): # lista todos os vendedors ao ativar a função 
    print("vendedores existentes: ")

    if not nome:
        documento = colecao_vendedor.find().sort("nome")
        for colecao in documento:
            print(colecao["nome"], colecao["cpf"])
    else:
        myquery = {"nome": nome}
        documento = colecao_vendedor.find(myquery)
        
        for vendedor in documento:
            print(vendedor)

def update_vendedor(id):
    # Procura o nome do vendedor dentro da coleção
    myquery = {"_id": ObjectId(id)}
    documento = colecao_vendedor.find_one(myquery)

    if documento is None:
        print("Vendedor não encontrado.")
        return
    
    print("Dados do vendedor: ", documento)

    novos_dados = {}

    # Altera os dados do vendedor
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
        colecao_vendedor.update_one( 
        {"_id": ObjectId(id)},       # O _id do mongo é imutavél, então aqui estamos permitindo que o vendedor
        {"$set": novos_dados}        # altere apenas as informações dele mesmo (documento)
        )
        print("Dados alterados com sucesso!")
    else:
        print("Nenhuma alteração foi realizada.")
