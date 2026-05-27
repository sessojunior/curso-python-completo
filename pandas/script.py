# Pandas

# Pandas é uma biblioteca de código aberto para análise de dados em Python. 
# Ela fornece estruturas de dados e funções para manipulação e análise de dados 
# de forma eficiente. 

# A principal estrutura de dados do Pandas é o DataFrame, que é uma 
# tabela bidimensional com rótulos de linha e coluna. 

# O Pandas é amplamente # utilizado para tarefas como limpeza de dados, 
# transformação, agregação e visualização. 

# Ele é construído sobre a biblioteca NumPy e é projetado para trabalhar bem 
# com grandes conjuntos de dados.

import pandas as pd

# Séries são uma estrutura de dados unidimensional do Pandas, semelhante a um array.
# Elas podem conter dados de diferentes tipos, como números, strings ou datas.

# DataFrames são estruturas de dados bidimensionais do Pandas, semelhantes a uma tabela.
# Eles consistem em linhas e colunas, onde cada coluna pode conter dados de um tipo

# Criar uma Série a partir de uma lista
serie_dados = [10, 20, 30, 40, 50]
serie = pd.Series(serie_dados)
print(serie)


# Criar um DataFrame a partir de um dicionário
dados = {
    'Nome': ['Alice', 'Bob', 'Charlie'],
    'Idade': [25, 30, 35],
    'Cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte']
}
df = pd.DataFrame(dados)
print(df)

'''
excel = "Estoque do armazém.xlsx"

df_excel = pd.read_excel(excel)
print(df_excel)
print(df_excel.head())  # Exibe as primeiras linhas do DataFrame

excel = ('calculos.xlsx'
excel = ´pd.read_excel(excel_dados, engine='openpyxl')
print(excel)
'''