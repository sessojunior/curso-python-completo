# Loops

# Estruturas de repetição permitem executar um bloco de código várias vezes, com base em uma condição ou iterando sobre uma sequência. Em Python, as principais estruturas de repetição são:

# 1. **while**: Executa um bloco de código enquanto uma condição for verdadeira.
# 2. **for**: Itera sobre uma sequência (como uma lista, tupla, string ou range) e executa um bloco de código para cada item da sequência.

# Exemplo de uso do while:
contador = 0
while contador < 5:
    print(f'Contador: {contador}')
    contador += 1 # Incrementa o contador para evitar um loop infinito
    if contador == 3:
        print('Contador chegou a 3, saindo do loop.')
        break # Encerra o loop quando o contador chegar a 3

    
# Exemplo de uso do for:
numeros = [1, 2, 3, 4, 5]
for numero in numeros:
    print(f'Número: {numero}')

# Exemplo de uso do for com range:
for i in range(6, 15 + 1):
    print(f'Índice: {i}')

# Exemplo do uso do for com range, incrementando de 2 em 2:
for i in range(0, 10, 2):
    print(f'Num: {i}')

# Exemplo de uso do for com string:
palavra = "Python"
for letra in palavra:
    print(f'Letra: {letra}')


carros: list[str] = []
add_car = input('Deseja adicionar um carro? (s/n): ')
while add_car == 's':
    if add_car.lower() == 's':
        carro = input('Digite o nome do carro: ')
        carros.append(carro)
    else:
        print('Opção inválida. Digite um nome de carro para adicionar um carro ou deixe em branco para sair.')
    add_car = input('Deseja adicionar outro carro? (s/n): ')

print('Carros adicionados:')
for carro in carros:
    print(f'- {carro}')

while True:
    resposta = input('Deseja continuar? (s/n): ')
    if resposta.lower() == 's':
        print('Continuando...')
    elif resposta.lower() == 'n':
        print('Encerrando o programa.')
        break
    else:
        print('Opção inválida. Digite "s" para continuar ou "n" para encerrar.')
        
numbers: list[int] = []
while True:
    num = input('Digite um número (ou "sair" para encerrar): ')
    if num.lower() == 'sair':
        print('Encerrando o programa.')
        break
    elif num.isdigit():
        numbers.append(int(num))
        if len(numbers) > 1:
            print(f'Último número adicionado: {numbers[-1]}')
            print(f'Número anterior: {numbers[-2]}')
        else:
            print(f'Número adicionado: {numbers[-1]}')
    else:
        print('Entrada inválida. Digite um número ou "sair" para encerrar.')
