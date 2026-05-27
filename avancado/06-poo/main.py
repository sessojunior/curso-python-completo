# Programação orientada a objetos (POO)

# A programação orientada a objetos (POO) é um paradigma de programação que organiza o código em torno de objetos,
# que são instâncias de classes. As classes são como moldes para criar objetos, 
# e os objetos possuem atributos (dados) e métodos (funções) que definem seu comportamento.

# Exemplo de uma classe em Python
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Olá, meu nome é {self.nome} e tenho {self.idade} anos.")

# Criando um objeto da classe Pessoa
pessoa1 = Pessoa("Alice", 30)
pessoa1.apresentar()

# Exemplo de outra classe em Python
class Carro:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def exibir_informacoes(self):
        print(f"Carro: {self.marca} {self.modelo}, Ano: {self.ano}")
        
    def ligar(self, chave = True):
        if chave:
            print(f"O {self.marca} {self.modelo} está ligado.")
        else:
            print(f"O {self.marca} {self.modelo} não pôde ser ligado.")

# Criando um objeto da classe Carro
carro1 = Carro("Toyota", "Corolla", 2020)
carro1.exibir_informacoes()
carro1.ligar()

carro2 = Carro("Honda", "Civic", 2019)
carro2.exibir_informacoes()
carro2.ligar(False)

print("---")

# Herança e Polimorfismo

# Herança é um conceito onde uma classe pode herdar atributos e métodos de outra classe.

# self.atributo - é publico, pode ser acessado de fora da classe
# self._atributo - é protegido, pode ser acessado dentro da classe e por classes filhas
# self.__atributo - é privado, só pode ser acessado dentro da classe

class Veiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def exibir_informacoes(self):
        print(f"Veículo: {self.marca} {self.modelo}")
    
class Moto(Veiculo):
    def __init__(self, marca, modelo, cilindradas):
        super().__init__(marca, modelo)
        self.cilindradas = cilindradas

    def exibir_informacoes(self):
        super().exibir_informacoes()
        print(f"Moto: {self.marca} {self.modelo} - Cilindradas: {self.cilindradas}cc")

moto1 = Moto("Yamaha", "MT-07", 689)
moto1.exibir_informacoes()

print("---")

# Polimorfismo é a capacidade de um objeto de uma classe ser tratado 
# como um objeto de outra classe, desde que ambas compartilhem uma interface comum.

# Exemplo de polimorfismo com as classes Carro e Moto, ambas herdando de Veiculo
def exibir_veiculo(veiculo):
    veiculo.exibir_informacoes()

exibir_veiculo(carro1)
exibir_veiculo(moto1)

print("---")

# Exemplo de polimorfismo com métodos
class Animal:
    def falar(self):
        pass

class Cachorro(Animal):
    def falar(self):
        print("Au au!")

class Gato(Animal):
    def falar(self):
        print("Miau!")

cachorro = Cachorro()
gato = Gato()

cachorro.falar()
gato.falar()

print("---")

# Exemplo de atributos privados, protegidos e públicos
class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular  # Atributo público
        self._saldo = saldo    # Atributo protegido
        self.__senha = "1234"  # Atributo privado

    def exibir_saldo(self):
        print(f"Saldo de {self.titular}: R${self._saldo}")

    def acessar_senha(self):
        return self.__senha 
    
conta = ContaBancaria("João", 1000)
conta.exibir_saldo()
print(conta.titular)  # Acesso ao atributo público
print(conta._saldo)   # Acesso ao atributo protegido (não recomendado)
print(conta.acessar_senha())  # Acesso ao atributo privado através de um método público

print("---")

# Encapsulamento é o conceito de ocultar os detalhes internos de uma classe e 
# expor apenas o necessário para o uso externo.

# Exemplo de encapsulamento com a classe ContaBancaria
class ContaBancariaEncapsulada:
    def __init__(self, titular, saldo):
        self.__titular = titular  # Atributo privado
        self.__saldo = saldo      # Atributo privado
    def acessar_titular(self):
        return self.__titular
    def exibir_saldo(self):
        print(f"Saldo de {self.__titular}: R${self.__saldo}")
    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Depósito de R${valor} realizado com sucesso.")
        else:
            print("Valor de depósito inválido.")    
    def sacar(self, valor):
        if valor > 0 and valor <= self.__saldo:
            self.__saldo -= valor
            print(f"Saque de R${valor} realizado com sucesso.")
        else:
            print("Valor de saque inválido ou saldo insuficiente.")
conta_encapsulada = ContaBancariaEncapsulada("Maria", 2000)
print(conta_encapsulada.acessar_titular())  # Acesso ao titular através de um método público
conta_encapsulada.exibir_saldo()
conta_encapsulada.depositar(500)
conta_encapsulada.exibir_saldo()
conta_encapsulada.sacar(300)
conta_encapsulada.exibir_saldo()
