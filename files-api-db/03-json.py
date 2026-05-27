# Arquivos JSON

# Arquivos JSON (JavaScript Object Notation) são uma forma leve de armazenar e transportar dados. 
# Eles são fáceis de ler e escrever para humanos, e fáceis de analisar e gerar para máquinas. 
# Em Python, podemos usar o módulo `json` para trabalhar com arquivos JSON.

import json

# Criando um dicionário Python
dados = {
    "nome": "João",
    "idade": 30,
    "cidade": "São Paulo"
}

arquivo_json = './files-api-db/dados.json'

# Escrevendo o dicionário em um arquivo JSON
with open(arquivo_json, 'w', encoding='utf-8') as arquivo:
    # O método json.dump() é usado para escrever um objeto Python em um arquivo JSON.
    json.dump(dados, arquivo, ensure_ascii=False, indent=4)
# Lendo o arquivo JSON de volta para um dicionário Python
with open(arquivo_json, 'r', encoding='utf-8') as arquivo:
    # O método json.load() é usado para ler o conteúdo de um arquivo JSON e 
    # convertê-lo de volta para um objeto Python (neste caso, um dicionário).
    dados_lidos = json.load(arquivo)
print(dados_lidos) # {'nome': 'João', 'idade': 30, 'cidade': 'São Paulo'}

# Podemos também trabalhar com listas de dicionários, o que é comum em arquivos JSON.
dados_lista = [
    {"nome": "João", "idade": 30, "cidade": "São Paulo"},
    {"nome": "Maria", "idade": 25, "cidade": "Rio de Janeiro"},
    {"nome": "Pedro", "idade": 35, "cidade": "Belo Horizonte"}
]
arquivo_json_lista = './files-api-db/dados_lista.json'
with open(arquivo_json_lista, 'w', encoding='utf-8') as arquivo:
    # O método json.dump() é usado para escrever o objeto Python 
    # (neste caso, a lista de dicionários) em um arquivo JSON.
    # O parâmetro ensure_ascii=False permite que caracteres acentuados sejam escritos corretamente no arquivo JSON, e indent=4 torna o arquivo mais legível.
    json.dump(dados_lista, arquivo, ensure_ascii=False, indent=4)
with open(arquivo_json_lista, 'r', encoding='utf-8') as arquivo:
    # O método json.load() é usado para ler o conteúdo de um arquivo JSON e 
    # convertê-lo de volta para um objeto Python (neste caso, uma lista de dicionários).
    dados_lista_lidos = json.load(arquivo)
print(dados_lista_lidos)
# [{'nome': 'João', 'idade': 30, 'cidade': 'São Paulo'}, {'nome': 'Maria', 'idade': 25, 'cidade': 'Rio de Janeiro'}, {'nome': 'Pedro', 'idade': 35, 'cidade': 'Belo Horizonte'}]

# Exibir lista formatada do arquivo JSON
for pessoa in dados_lista_lidos:
    print(f"Nome: {pessoa['nome']}, Idade: {pessoa['idade']}, Cidade: {pessoa['cidade']}")


