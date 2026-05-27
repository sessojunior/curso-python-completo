def soma(a, b):
    return a + b

def validar_email(email):
    if "@" in email and "." in email:
        return True
    return False

def validar_senha(senha):
    if len(senha) >= 8:
        return True
    return False

def validar_idade(idade):
    if idade >= 18:
        return True
    return False
