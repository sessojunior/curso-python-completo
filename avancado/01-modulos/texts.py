# Módulo de textos (texts.py)
def contar_palavras(texto):
    """Conta o número de palavras em um texto."""
    palavras = texto.split()
    return len(palavras)

def contar_caracteres(texto):
    """Conta o número de caracteres em um texto, incluindo espaços."""
    return len(texto)

def contar_letras(texto):
    """Conta o número de letras em um texto, ignorando espaços."""
    letras = texto.replace(" ", "")
    return len(letras)

def contar_frases(texto):
    """Conta o número de frases em um texto, considerando pontos finais, interrogações e exclamações."""
    frases = texto.split('.')
    frases += texto.split('?')
    frases += texto.split('!')
    return len(frases) - 1  # Subtrai 1 para ajustar a contagem final
  
