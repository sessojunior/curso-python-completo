# Tratamento de erros no Python

# O tratamento de erros é uma parte importante do desenvolvimento de software, 
# pois permite lidar com situações inesperadas de forma controlada.

# Em Python, os erros são representados por exceções.
# Você pode usar blocos try-except para capturar e tratar essas exceções.

# Exemplo de tratamento de erros
try:
    resultado = 10 / 0
except ZeroDivisionError as e:
    print(f"Ocorreu um erro: {e}")
# Você também pode usar o bloco else para executar código que deve ser executado 
# se não ocorrer nenhum erro, e o bloco finally para executar código que deve 
# ser executado independentemente de ocorrer um erro ou não.
finally:
    print("Este bloco será executado sempre, independentemente de erros.")

# Exemplo de tratamento de erros com try e except
try:
    numero = int(input("Digite um número: "))
    print(f"O número digitado foi: {numero}")
except:
    print(f"Ocorreu um erro ao tentar converter a entrada para um número inteiro.")

# Exemplo de tratamento de erros com try e except
try:
    with open("arquivo_inexistente.txt", "r") as arquivo:
        conteudo = arquivo.read()
except FileNotFoundError as e:
    print(f"Ocorreu um erro: {e}")
    
# Exemplo de tratamento de erros com try, except e else
try:
    numero = int(input("Digite um número: "))
except ValueError as e:
    print(f"Ocorreu um erro: {e}")
else:
    print(f"O número digitado foi: {numero}")
finally:
    print("Este bloco será executado sempre, independentemente de erros.")

# Exemplo de tratamento de erros com try, except e finally
def validaIdade(idade):
    if idade < 0:
        raise ValueError("A idade não pode ser negativa.")
    elif idade < 18:
        raise ValueError("A idade deve ser maior ou igual a 18 anos.")
    else:
        print("Idade válida.")
try:
    idade = int(input("Digite sua idade: "))
    validaIdade(idade)
except ValueError as e:
    print(f"Ocorreu um erro: {e}")
finally:
    print("Este bloco será executado sempre, independentemente de erros.")
