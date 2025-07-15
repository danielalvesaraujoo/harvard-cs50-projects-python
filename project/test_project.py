from project import escolher_palavra, atualizar_palavra_escondida, jogada

def test_escolher_palavra():
    # Testa se a palavra escolhida está na lista fornecida
    palavras = ['harry', 'hermione', 'ron']
    palavra = escolher_palavra(palavras)
    assert palavra in palavras

def test_atualizar_palavra_escondida():
    palavra_sorteada = 'harry'
    palavra_escondida = '-----'

    # Revela uma letra que está na palavra
    resultado = atualizar_palavra_escondida(palavra_sorteada, palavra_escondida, 'r')
    assert resultado == '--rr-'

    # Revela outra letra
    resultado = atualizar_palavra_escondida(palavra_sorteada, resultado, 'h')
    assert resultado == 'h-rr-'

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
