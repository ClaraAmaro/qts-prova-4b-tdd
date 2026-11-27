# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================

from app.biblioteca.emprestimo import calcular_multa_atraso

def test_devolucao_em_dia():
    resultado = calcular_multa_atraso(0)

    assert resultado == 0.0

def test_professor_com_desconto():
    resultado = calcular_multa_atraso(4, "professor")

    assert resultado == 3.00

def test_professor_letras_maiusculas():
    resultado = calcular_multa_atraso(10, "PROFESSOR")

    assert resultado == 17.50

def test_professor_com_espacos():
    resultado = calcular_multa_atraso(10, " Professor ")

    assert resultado == 17.50

def test_funcionario_com_desconto():
    resultado = calcular_multa_atraso(10, "funcionario")

    assert resultado == 28.00

def test_limite_maximo_multa():
    resultado = calcular_multa_atraso(25, "aluno")

    assert resultado == 60.00
