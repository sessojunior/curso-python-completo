# Módulos

# Módulos são arquivos Python que contêm definições e instruções. 
# Eles permitem organizar o código em partes reutilizáveis e facilitam a manutenção.

# Importando um módulo nativo do Python
import math
import random

# Importando um módulo personalizado calc.py
import calc

# Importando uma função específica do módulo randomico.py
from randomico import gerar_numero_aleatorio as gerar_numero

# Importando apenas algumas funções do módulo texts.py
from texts import contar_palavras, contar_caracteres

# Usando uma função do módulo math
raiz_quadrada = math.sqrt(16)
print(f"A raiz quadrada de 16 é: {raiz_quadrada}")

# Criando um módulo personalizado
# Calculando a área de um círculo usando o módulo math
def calcular_area_circulo(raio):
    """Calcula a área de um círculo dado o raio."""
    area = math.pi * (raio ** 2)
    return area

# Usando funções do módulo calc
soma = calc.somar(5, 3)
subtracao = calc.subtrair(5, 3)
multiplicacao = calc.multiplicar(5, 3)
divisao = calc.dividir(5, 3)

# Exibindo os resultados
print(f"Soma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")
print(f"Divisão: {divisao}")

# Usando funções do módulo texts
texto = "Olá, mundo! Este é um exemplo de texto."
num_palavras = contar_palavras(texto)
num_caracteres = contar_caracteres(texto)
print(f"Número de palavras: {num_palavras}")
print(f"Número de caracteres: {num_caracteres}")

# Usando a função do módulo randomico
numero_aleatorio = gerar_numero(1, 100)
print(f"Número aleatório entre 1 e 100: {numero_aleatorio}")

# Usando a função do módulo random nativo para gerar um número aleatório
numero_aleatorio_nativo = random.randint(1, 500)
print(f"Número aleatório entre 1 e 500: {numero_aleatorio_nativo}")