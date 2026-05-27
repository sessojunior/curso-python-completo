# Testes com UnitTest

# O UnitTest é um framework de teste integrado ao Python, que permite 
# criar e executar testes automatizados para verificar o comportamento do código. 

# Ele é inspirado no framework JUnit do Java e é amplamente utilizado para garantir 
# a qualidade do código.

import unittest

from testes.funcoes import soma, validar_email, validar_senha, validar_idade


class TestSoma(unittest.TestCase):
    def test_soma_positiva(self):
        '''Testa a função soma'''
        self.assertEqual(soma(2, 3), 5)

    def test_soma_negativa(self):
        '''Testa a função soma com números negativos'''
        self.assertEqual(soma(-2, -3), -5)

    def test_soma_mista(self):
        '''Testa a função soma com números mistos'''
        self.assertEqual(soma(-2, 3), 1)

class TestValidacao(unittest.TestCase):
    def test_validar_email_valido(self):
        '''Testa a função de validação de email'''
        self.assertTrue(validar_email("teste@email.com"))

    def test_validar_email_invalido(self):
        '''Teste para verificar a validação de email inválido'''
        self.assertFalse(validar_email("testeemail.com"))

    def test_validar_senha_valida(self):
        '''Teste para verificar a validação de senha''' 
        self.assertTrue(validar_senha("senha123"))

    def test_validar_senha_invalida(self):
        '''Teste para verificar a validação de senha inválida'''
        self.assertFalse(validar_senha("senha"))

    def test_validar_idade_valida(self):
        '''Teste para verificar a validação de idade'''
        self.assertTrue(validar_idade(18))

    def test_validar_idade_invalida(self):
        '''Teste para verificar a validação de idade inválida'''
        self.assertFalse(validar_idade(17))


if __name__ == "__main__":
    unittest.main()
