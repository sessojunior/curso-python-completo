# Consumo de APIs

# APIs (Application Programming Interfaces) são conjuntos de regras e protocolos que permitem que diferentes softwares 
# se comuniquem entre si.

# Em Python, podemos usar a biblioteca `requests` para consumir APIs de forma simples e eficiente.
import requests

posts = []

# Exemplo de consumo de uma API pública (JSONPlaceholder)
url = 'https://jsonplaceholder.typicode.com/posts'
response = requests.get(url)
print(f"Status Code: {response.status_code}")  # Verificar o status da resposta
if response.status_code == 200:
    # A resposta da API é convertida para um objeto Python (neste caso, uma lista de dicionários) usando o método .json()
    posts = response.json()
    # print(posts)
else:
    print(f"Erro ao acessar a API: {response.status_code}")
print(f"Total de posts: {len(posts)}")
# Exibir os primeiros 25 posts
for post in posts[:25]:
    print(f"ID: {post['id']}, Título: {post['title']}")

print("\n" + "="*50 + "\n")

# Exemplo de criação de um novo post usando a API (POST)
print("Criando um novo post...")
novo_post = {
    "title": "Meu novo post",
    "body": "Este é o conteúdo do meu novo post.",
    "userId": 1
}
response_post = requests.post(url, json=novo_post)
print(f"Status Code (POST): {response_post.status_code}")
if response_post.status_code == 201:
    post_criado = response_post.json()
    print(f"Post criado com ID: {post_criado['id']}")
else:
    print(f"Erro ao criar o post: {response_post.status_code}")
print(f"Resposta da API (POST): {response_post.json()}")

print("\n" + "="*50 + "\n")

# Exemplo de atualização de um post existente usando a API (PUT)
print("Atualizando um post existente...")
post_id = 1
atualizacao_post = {
    "id": post_id,
    "title": "Título atualizado",
    "body": "Conteúdo atualizado do post.",
    "userId": 1
}
response_put = requests.put(f"{url}/{post_id}", json=atualizacao_post)
print(f"Status Code (PUT): {response_put.status_code}")
if response_put.status_code == 200:
    post_atualizado = response_put.json()
    print(f"Post atualizado: {post_atualizado}")
else:
    print(f"Erro ao atualizar o post: {response_put.status_code}")
    print(f"Resposta da API (PUT): {response_put.json()}")

print("\n" + "="*50 + "\n")

# Exemplo de exclusão de um post usando a API (DELETE)
print("Excluindo um post...")
post_id_excluir = 1
response_delete = requests.delete(f"{url}/{post_id_excluir}")
print(f"Status Code (DELETE): {response_delete.status_code}")
if response_delete.status_code == 200:
    print(f"Post com ID {post_id_excluir} excluído com sucesso.")
else:
    print(f"Erro ao excluir o post: {response_delete.status_code}")
    print(f"Resposta da API (DELETE): {response_delete.json()}")
