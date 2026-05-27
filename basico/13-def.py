# Funções

# Função é um bloco de código que realiza uma tarefa específica e pode ser reutilizado em 
# diferentes partes do programa. 
# As funções ajudam a organizar o código, tornando-o mais legível e fácil de manter.

# Exemplo de função que calcula o quadrado de um número
def quadrado(numero: float) -> float:
    return numero ** 2

# Usando a função
print(quadrado(5))  # Saída: 25.0

def saudacao():
    print("Olá! Bem-vindo ao curso de Python.")

def saudacao2(nome: str):
    print(f"Olá, {nome}! Bem-vindo ao curso de Python.")
    
saudacao()  # Saída: Olá! Bem-vindo ao curso de Python.
saudacao2("Maria")  # Saída: Olá, Maria! Bem-vindo

def soma(a: float, b: float) -> float:
    return a + b

resultado = soma(3, 5)
print(resultado)  # Saída: 8.0

