# Manipulação de arquivos

# Exemplo de criar um arquivo, ler, escrever, fechar, apagar, alterar, verificar se existe, etc.

# Primeiro, importar a biblioteca os para manipulação de arquivos e diretórios
from importlib.resources import path
import os

file = './files-api-db/arquivo.txt'

# Verificar se um arquivo existe
file_exists = os.path.exists(file)
print(f'O arquivo existe? {file_exists}')

# Criar um arquivo
if not file_exists:
  print('Criando o arquivo...')
  # Escrever no arquivo, com formatação UTF-8
  arquivo = open(file, 'w', encoding='utf-8')  # 'w' para escrita, 'r' para leitura, 'a' para adicionar
  arquivo.write('Olá, este é um arquivo de exemplo.\n') # Escrever uma linha no arquivo
  arquivo.write('Este arquivo foi criado para demonstrar a manipulação de arquivos em Python.\n') # Escrever outra linha no arquivo
  arquivo.close()  # Fechar o arquivo após a escrita
else:
  print('O arquivo já existe, não será criado novamente.')

# Ler o conteúdo do arquivo
print('Lendo o conteúdo do arquivo...')
arquivo = open(file, 'r', encoding='utf-8')  # Abrir o arquivo para leitura
conteudo = arquivo.read()  # Ler todo o conteúdo do arquivo
print('Conteúdo do arquivo:')
print(conteudo)  # Imprimir o conteúdo do arquivo

# Adicionar mais conteúdo ao arquivo
print('Adicionando mais conteúdo ao arquivo...')
arquivo = open(file, 'a', encoding='utf-8')  # Abrir o arquivo para adicionar conteúdo
arquivo.write('Esta linha foi adicionada posteriormente.\n')  # Escrever uma nova linha
arquivo.close()  # Fechar o arquivo após a escrita

# Verificar o conteúdo atualizado do arquivo
print('Lendo o conteúdo atualizado do arquivo...')
arquivo = open(file, 'r', encoding='utf-8')  # Abrir o arquivo para leitura
conteudo_atualizado = arquivo.read()  # Ler todo o conteúdo do arquivo
print('Conteúdo atualizado do arquivo:')
print(conteudo_atualizado)  # Imprimir o conteúdo atualizado do arquivo

# Remover uma linha específica do arquivo (exemplo: remover a linha que contém "adicionada posteriormente")
print('Removendo a linha que contém "adicionada posteriormente"...')
try:
    with open(file, 'r', encoding='utf-8') as arquivo:
        linhas = arquivo.readlines()  # Ler todas as linhas do arquivo

    with open(file, 'w', encoding='utf-8') as arquivo:
        for linha in linhas:
            if 'adicionada posteriormente' not in linha:  # Verificar se a linha contém a frase a ser removida
                arquivo.write(linha)  # Escrever a linha de volta no arquivo se não contiver a frase
    print('Linha removida com sucesso.')
except FileNotFoundError:
    print('O arquivo não foi encontrado.')
except PermissionError:
    print('Permissão negada para modificar o arquivo.')
except Exception as e:
    print(f'Ocorreu um erro ao modificar o arquivo: {e}')
print('Lendo o conteúdo atualizado do arquivo após a remoção...')
arquivo = open(file, 'r', encoding='utf-8')  # Abrir o arquivo para leitura
conteudo_atualizado = arquivo.read()  # Ler todo o conteúdo do arquivo
print('Conteúdo atualizado do arquivo após a remoção:')
print(conteudo_atualizado)  # Imprimir o conteúdo atualizado do arquivo após a

# Apagar o arquivo
print('Apagando o arquivo...')
try:
    os.remove(file)  # Apagar o arquivo
    print('Arquivo apagado com sucesso.')
except FileNotFoundError:
    print('O arquivo não foi encontrado.')
except PermissionError:
    print('Permissão negada para apagar o arquivo.')
except Exception as e:
    print(f'Ocorreu um erro ao apagar o arquivo: {e}')

print('---')

arquivo_tasks = './files-api-db/tasks.txt'

# Adicionar tarefas a um arquivo de texto
def adicionar_tarefa(tarefa):
    try:
        with open(arquivo_tasks, 'a', encoding='utf-8') as arquivo:
            arquivo.write(f'{tarefa}\n')  # Escrever a tarefa no arquivo, seguida de uma nova linha
        print(f'Tarefa "{tarefa}" adicionada com sucesso.')
    except Exception as e:
        print(f'Ocorreu um erro ao adicionar a tarefa: {e}')
        
# Exemplo de uso da função para adicionar tarefas
adicionar_tarefa('Comprar leite')
adicionar_tarefa('Estudar Python')
adicionar_tarefa('Fazer exercícios de programação')

# Ler e exibir as tarefas do arquivo
def ler_tarefas():
    try:
        with open(arquivo_tasks, 'r', encoding='utf-8') as arquivo:
            tarefas = arquivo.readlines()  # Ler todas as linhas do arquivo
        print('Tarefas atuais:')
        for tarefa in tarefas:
            print(tarefa.strip())  # Imprimir cada tarefa, removendo espaços em branco
    except FileNotFoundError:
        print('O arquivo de tarefas não foi encontrado.')
    except Exception as e:
        print(f'Ocorreu um erro ao ler as tarefas: {e}')

# Exemplo de uso da função para ler tarefas
ler_tarefas()

# Remover espaços e linhas em branco do arquivo de tarefas
def limpar_tarefas():
    try:
        with open(arquivo_tasks, 'r', encoding='utf-8') as arquivo:
            tarefas = arquivo.readlines()  # Ler todas as linhas do arquivo

        with open(arquivo_tasks, 'w', encoding='utf-8') as arquivo:
            for tarefa in tarefas:
                tarefa_limpa = tarefa.strip()  # Remover espaços em branco
                if tarefa_limpa:  # Verificar se a linha não está vazia
                    arquivo.write(f'{tarefa_limpa}\n')  # Escrever a tarefa limpa de volta no arquivo
        print('Tarefas limpas com sucesso.')
    except FileNotFoundError:
        print('O arquivo de tarefas não foi encontrado.')
    except Exception as e:
        print(f'Ocorreu um erro ao limpar as tarefas: {e}')
        
# Exemplo de uso da função para limpar tarefas
limpar_tarefas()
print('---')
print('Tarefas após limpeza:')
ler_tarefas()
