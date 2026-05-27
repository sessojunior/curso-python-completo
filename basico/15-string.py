# Strings e formatação, f-strings

# Em Python, uma string é uma sequência de caracteres usada para representar texto.

# As strings podem ser criadas usando aspas simples (' '), aspas duplas (" ") 
# ou aspas triplas (''' ''' ou """ """).

# As f-strings, ou formatted string literals, são uma maneira de formatar strings de 
# forma mais legível e eficiente. 
# Elas permitem que você insira expressões dentro de uma string, usando chaves {}.

# Exemplo de string usando aspas simples
nome = 'João'
print(nome)  # Saída: João

# Exemplo de string usando aspas duplas
sobrenome = "Silva"
print(sobrenome)  # Saída: Silva

# Exemplo de string usando aspas triplas
descricao = '''
João é um estudante de Python.
Ele gosta de aprender novas linguagens de programação.
Ele tem 25 anos.
'''
print(descricao)

# Exemplo de f-string para formatar uma string
idade = 25
mensagem = f"{nome} {sobrenome} tem {idade} anos."
print(mensagem)  # Saída: João Silva tem 25 anos.
