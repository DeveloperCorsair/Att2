# Conexão com o MongoDB
import os
import pymongo
from dotenv import load_dotenv

# Lê o arquivo .env para acessar a chave do banco
load_dotenv()

# Armazena a chave dentro de outra váriavel
CHAVE_DB = os.getenv("CHAVE_DB")

client = pymongo.MongoClient(CHAVE_DB)

db = client["mercado_livre"]