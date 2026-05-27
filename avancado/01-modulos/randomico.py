# Módulo de números aleatórios (random.py)
def gerar_numero_aleatorio(inicio: int, fim: int) -> int:
    """Gera um número aleatório entre o início e o fim (inclusive)."""
    import random
    return random.randint(inicio, fim)

def gerar_lista_aleatoria(tamanho: int, inicio: int, fim: int) -> list:
    """Gera uma lista de números aleatórios de um determinado tamanho e intervalo."""
    import random
    return [random.randint(inicio, fim) for _ in range(tamanho)]

