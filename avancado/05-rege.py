# Regex

# O módulo re é utilizado para trabalhar com expressões regulares em Python. 
# Ele fornece funções para buscar, substituir e manipular strings com base em 
# padrões definidos por expressões regulares.

# Caracteres especiais em expressões regulares:
# . - Corresponde a qualquer caractere, exceto uma nova linha.
# ^ - Corresponde ao início da string.
# $ - Corresponde ao final da string.
# * - Corresponde a zero ou mais ocorrências do padrão anterior.
# + - Corresponde a uma ou mais ocorrências do padrão anterior.
# ? - Corresponde a zero ou uma ocorrência do padrão anterior.
# [] - Define um conjunto de caracteres a serem correspondidos.
# () - Agrupa padrões e captura o texto correspondente.
# \ - Caracter de escape para caracteres especiais.
# \s - Corresponde a qualquer caractere de espaço em branco.
# \d - Corresponde a qualquer dígito.
# \w - Corresponde a qualquer caractere alfanumérico ou sublinhado.
# \b - Corresponde a uma borda de palavra.

# Exemplo de uso do módulo re
import re

# Buscar um padrão em uma string
texto = "O número de telefone é 123-456-7890."
padrao = r'\d{3}-\d{3}-\d{4}'  # Padrão para um número de telefone
resultado = re.search(padrao, texto)
if resultado:
    print(f"Número de telefone encontrado: {resultado.group()}")
else:
    print("Número de telefone não encontrado.")

# Substituir um padrão em uma string
novo_texto = re.sub(padrao, 'XXX-XXX-XXXX', texto)
print(f"Texto após substituição: {novo_texto}")

# Exemplo de uso do módulo re para validar um email
def validar_email(email):
    padrao_email = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if re.match(padrao_email, email):
        print("Email válido.")
    else:
        print("Email inválido.")
validar_email("teste@gmail.com")
validar_email("email_invalido")
validar_email("teste@teste")
validar_email("@teste.com")

# Exemplo do uso do módulo re para scraping de dados
# Irá obter o que está na classe produto, dentro de h2 e p, 
# mesmo se estas classes tiverem mais classes ou outros atributos 
# e elementos dentro delas, independentemente da ordem dentro da div.
html = """<div class="produto">
    <h2>Produto 1</h2>
    <p>Preço: R$ 100,00</p>
</div>
<div class="produto">
    <h2>Produto 2</h2>
    <p>Preço: R$ 200,00</p>
</div>"""
padrao_produto = r'<div class="produto">.*?<h2>(.*?)</h2>.*?<p>Preço: R\$ (.*?)</p>.*?</div>'
produtos = re.findall(padrao_produto, html, re.DOTALL)
for produto in produtos:
    nome, preco = produto
    print(f"Produto: {nome}, Preço: R$ {preco}")

# Substituindo palavras com regex em uma string
texto = "O gato está no telhado. O gato é preto." 
novo_texto = re.sub(r'\bgato\b', 'cachorro', texto)
print(novo_texto)

# Validando um CEP com regex
def validar_cep(cep):
    padrao_cep = r'^\d{5}-\d{3}$'
    if re.match(padrao_cep, cep):
        print("CEP válido.")
    else:
        print("CEP inválido.")
validar_cep("12345-678")
validar_cep("12345678")
