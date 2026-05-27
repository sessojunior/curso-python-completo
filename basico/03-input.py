# Input de dados

# A função input() é usada para obter dados do usuário.
nome = input('Digite seu nome: ')
print('Olá, ' + nome + '!')
print('Bem-vindo ao curso de Python,', nome, '!')

idade = input('Digite sua idade: ')
print('Você tem ' + idade + ' anos.')

anos_para_aposentadoria = 65 - int(idade)
print('Faltam ' + str(anos_para_aposentadoria) + ' anos para você se aposentar.')
