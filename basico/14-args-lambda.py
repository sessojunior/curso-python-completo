# Argumentos e funções lambda

# Argumentos são os valores que passamos para uma função quando a chamamos. 
# Eles são usados para fornecer dados de entrada para a função, 
# permitindo que ela execute sua tarefa com base nesses dados.

# Função lambda é uma função anônima, ou seja, uma função sem nome. 
# Elas são usadas para criar funções simples e rápidas, geralmente em uma única linha de código.

# Exemplo de função com argumentos padrão
def saudacao(nome: str = "Visitante") -> None:
    print(f"Olá, {nome}! Bem-vindo ao curso de Python.")

saudacao()  # Saída: Olá, Visitante! Bem-vindo ao curso de Python.
saudacao("Maria")  # Saída: Olá, Maria! Bem-vindo ao curso de Python.

# Exemplo de função lambda que calcula o quadrado de um número
quadrado_lambda = lambda x: x ** 2
print(quadrado_lambda(5))  # Saída: 25

# Exemplo de função lambda que soma dois números
soma_lambda = lambda a, b: a + b
print(soma_lambda(3, 5))  # Saída: 8

# Exemplo de função com argumentos variáveis
def somar(*args: float) -> float:
    return sum(args)
print(somar(1, 2, 3, 4))  # Saída: 10.0
