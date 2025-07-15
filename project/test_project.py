from project import escolher_palavra, atualizar_palavra_escondida, jogada

def test_jogada_nova_letra_correta():
    palavra_sorteada = 'ron'
    palavra_escondida = '---'
    letras_adivinhadas = []

    nova_palavra, letras, perdeu_tentativa = jogada(letras_adivinhadas, 'r', palavra_sorteada, palavra_escondida)
    assert nova_palavra == 'r--'
    assert 'r' in letras
    assert perdeu_tentativa is False

def test_jogada_nova_letra_errada():
    palavra_sorteada = 'ron'
    palavra_escondida = '---'
    letras_adivinhadas = []

    nova_palavra, letras, perdeu_tentativa = jogada(letras_adivinhadas, 'x', palavra_sorteada, palavra_escondida)
    assert nova_palavra == '---'
    assert 'x' in letras
    assert perdeu_tentativa is True

def test_jogada_letra_repetida():
    palavra_sorteada = 'ron'
    palavra_escondida = 'r--'
    letras_adivinhadas = ['r']

    nova_palavra, letras, perdeu_tentativa = jogada(letras_adivinhadas, 'r', palavra_sorteada, palavra_escondida)
    # A palavra escondida não muda, e não perde tentativa
    assert nova_palavra == palavra_escondida
    assert perdeu_tentativa is False
    # Letras adivinhadas não devem adicionar repetida novamente
    assert letras.count('r') == 1
