# Arquivos CSV

# Importando a biblioteca CSV para manipulação de arquivos CSV
import csv

file_csv = './files-api-db/dados.csv'

# Criar um arquivo CSV e escrever dados nele
print('Criando um arquivo CSV e escrevendo dados...')
with open(file_csv, 'w', newline='', encoding='utf-8') as arquivo:
    escritor_csv = csv.writer(arquivo)
    escritor_csv.writerow(['Nome', 'Idade', 'Cidade'])
    escritor_csv.writerow(['Alice', 30, 'São Paulo'])
    escritor_csv.writerow(['Bob', 25, 'Rio de Janeiro'])
    escritor_csv.writerow(['Charlie', 35, 'Belo Horizonte'])
print('Arquivo CSV criado com sucesso.')

print('---')

# Ler o conteúdo do arquivo CSV
print('Lendo o conteúdo do arquivo CSV...')
with open(file_csv, 'r', encoding='utf-8') as arquivo:
    leitor_csv = csv.reader(arquivo)
    for linha in leitor_csv:
        print(linha)
print('Conteúdo do arquivo CSV lido com sucesso.')

print('---')

# Adicionar mais dados ao arquivo CSV
print('Adicionando mais dados ao arquivo CSV...')
with open(file_csv, 'a', newline='', encoding='utf-8') as arquivo:
    escritor_csv = csv.writer(arquivo)
    escritor_csv.writerow(['Diana', 28, 'Curitiba'])
print('Dados adicionados ao arquivo CSV com sucesso.')

print('---')

# Ler o conteúdo atualizado do arquivo CSV
print('Lendo o conteúdo atualizado do arquivo CSV...')
with open(file_csv, 'r', encoding='utf-8') as arquivo:
    leitor_csv = csv.reader(arquivo)
    for linha in leitor_csv:
        print(linha)
print('Conteúdo atualizado do arquivo CSV lido com sucesso.')
