# Headers no API

# Exemplo de uso de headers em uma requisição GET
import requests

# Token de autenticação (exemplo fictício)
token = "seu_token_aqui"
# URL da API (exemplo fictício)
url = "https://jsonplaceholder.typicode.com/posts"
# Definindo os headers para a requisição
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

dados = []  # Variável para armazenar os dados recebidos da API

# Fazendo a requisição GET com os headers
response = requests.get(url, headers=headers)
print(f"Status Code: {response.status_code}")
if response.status_code == 200:
    dados = response.json()
    print(f"Total de posts: {len(dados)}")
    for post in dados[:25]:
        print(f"ID: {post['id']}, Título: {post['title']}")
else:
    print(f"Erro ao acessar a API: {response.status_code}")
    print(f"Resposta da API: {response.json()}")
    
# Salva os dados recebidos em um arquivo JSON
import json
with open('./apis/posts.json', 'w', encoding='utf-8') as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=4)
    print("Dados salvos em './apis/posts.json' com sucesso.")
    