from bson import ObjectId
from config.database import db

colecao_produto = db["produto"]

# PRODUTO
def create_produto():
    nome = input("Nome do produto: ")
    valor_unitario = float(input("Qual o valor do produto: "))
    descricao = input("Dê uma descrição: ")
    marca = input("Qual a marca: ")
    instrucoes_de_uso = input("Tem instruções? Quais: ")
    categoria = input("Categoria: ")
    estoque = int(input("Estoque: "))
    ativo = input("O produto está ativo (S/N)? ").upper() == "S"
    documento = {
             "nome": nome,
             "valor_unitario": valor_unitario,
             "descricao": descricao,
             "marca": marca,
             "instrucoes_de_uso": instrucoes_de_uso,
             "categoria": categoria,
             "estoque": estoque,
             "ativo": ativo
            }
    
    colecao = colecao_produto.insert_one(documento)
    print("Documento inserido com ID ", colecao.inserted_id)

def delete_produto(id):
    myquery = {"_id": ObjectId(id)} # Transforma o id que vem do Mongo em texto
    resultado = colecao_produto.delete_one(myquery)

    if resultado.deleted_count:
        print("Produto deletado!", resultado)
    else:
        print("Não foi possível deletar o produto.")

def read_produto(nome):
    print("Aqui estão os produtos existentes: ")

    if not nome:
        documento = colecao_produto.find().sort("nome")
    else:
        myquery = {"nome": nome}
        documento = colecao_produto.find(myquery)
        
    for produto in documento:
        print(produto)

def update_produto(id):
    documento = colecao_produto.find_one({"_id": ObjectId(id)})

    if documento is None:
        print("Produto não encontrado.")
        return

    novos_dados = {}

    nome = input("Mudar Nome: ")
    if nome:
        novos_dados["nome"] = nome

    valor_unitario = input("Mudar valor unitário: ")
    if valor_unitario:
        novos_dados["valor_unitario"] = float(valor_unitario)

    descricao = input("Mudar descrição: ")
    if descricao:
        novos_dados["descricao"] = descricao

    marca = input("Mudar marca: ")
    if marca:
        novos_dados["marca"] = marca

    instrucoes_de_uso = input("Mudar Instruções de uso: ")
    if instrucoes_de_uso:
        novos_dados["instrucoes_de_uso"] = instrucoes_de_uso

    categoria = input("Mudar categoria:")
    if categoria:
        novos_dados["categoria"] = categoria

    estoque = input("Mudar estoque:")
    if estoque:
        novos_dados["estoque"] = int(estoque)

    if novos_dados:
        colecao_produto.update_one(
            {"_id": ObjectId(id)},
            {"$set": novos_dados}
        )
        print("Dados do produto atualizados com sucesso!")
    else:
        print("Não foi possível atualizar os dados do produto.")    