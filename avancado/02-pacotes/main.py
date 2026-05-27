# Pacotes

# Pacotes são uma forma de organizar módulos em hierarquias de diretórios. 
# Eles permitem que você agrupe módulos relacionados e evite conflitos de nomes. 

# Um pacote é simplesmente um diretório que contém um arquivo especial chamado `__init__.py`, 
# que pode estar vazio ou conter código de inicialização para o pacote.

# Importando pacotes e módulos
import dependencies.saudacao # Ou importar como from dependencies import saudacao
import dependencies.calcula # Ou importar como from dependencies import calcula

# Usando as funções do pacote
dependencies.saudacao.ola()
resultado_soma = dependencies.calcula.soma(5, 3)
print(f"O resultado da soma é: {resultado_soma}")

