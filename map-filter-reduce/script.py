# Programação funcional é um paradigma de programação que 
# trata a computação como a avaliação de funções matemáticas 
# e evita o estado mutável e os dados mutáveis.

# Map, Filter e Reduce são funções de ordem superior que
# permitem aplicar uma função a cada item de um iterável,

# Map: Aplica uma função a cada item de um iterável e 
# retorna um novo iterável com os resultados.

# Filter: Filtra os itens de um iterável com base em uma
# função de teste e retorna um novo iterável com os itens que
# passam no teste.

# Reduce: Aplica uma função cumulativa a itens de um iterável
# da esquerda para a direita, reduzindo o iterável a um único
# valor.

# Para usar a função Reduce, é necessário importar a 
# função reduce de functools.
from functools import reduce

# Exemplo de uso do Map
print("Map")
numeros = [1, 2, 3, 4, 5]
print(numeros)  # Saída: [1, 2, 3, 4, 5]
quadrados = list(map(lambda x: x**2, numeros))
print(quadrados)  # Saída: [1, 4, 9, 16, 25]

print("---")

# Exemplo de uso do Filter
print("Filter")
numeros = [1, 2, 3, 4, 5]
print(f"numeros: {numeros}")  # Saída: [1, 2, 3, 4, 5]
# total da soma de todos os números
soma = sum(numeros)
print(f"soma: {soma}")  # Saída: 15
# média dos números
media = soma / len(numeros)
print(f"media: {media}")  # Saída: 3.0
# filtrar os números maiores que a média
numeros_maiores_que_media = list(filter(lambda x: x > media, numeros))
print(f"numeros maiores que a média: {numeros_maiores_que_media}")  # Saída: [4, 5]
# tornar lista em maiúscula
frutas = ["maçã", "banana", "laranja", "uva"]
frutas_maiusculas = list(map(lambda x: x.upper(), frutas))
print(f"frutas em maiúsculas: {frutas_maiusculas}")  # Saída: ['MAÇÃ', 'BANANA', 'LARANJA', 'UVA']

# Exemplo de uso do filter para filtrar nomes com mais de 5 caracteres
nomes = ["Alice", "Bob", "Charlie", "David", "Eve"]
nomes_com_mais_de_5_caracteres = list(filter(lambda x: len(x) > 5, nomes))
print(f"nomes com mais de 5 caracteres: {nomes_com_mais_de_5_caracteres}")  # Saída: ['Charlie', 'David']

print("---")

# Exemplo de uso do Reduce
print("Reduce")
numeros = [1, 2, 3, 4, 5]
print(f"numeros: {numeros}")  # Saída: [1, 2, 3, 4, 5]
# calcular a soma de todos os números
soma = reduce(lambda x, y: x + y, numeros)
print(f"soma: {soma}")  # Saída: 15
# calcular o produto de todos os números, começando com 5
produto = reduce(lambda x, y: x * y, numeros, 5)
print(f"produto, começando com 5: {produto}")  # Saída: 1200
# lista de frases
frases = ["Olá, mundo!", "Python é incrível.", "Programação funcional é poderosa."]
# calcular o número total de caracteres em todas as frases
total_caracteres = reduce(lambda x, y: x + len(y), frases, 0)
print(f"total de caracteres em todas as frases: {total_caracteres}")  # Saída: 72
