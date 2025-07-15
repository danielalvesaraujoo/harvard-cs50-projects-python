import random

def main():
    palavras = ['harry', 'hermione', 'ron', 'dumbledore', 'voldemort','draco','patronum','hogwarts','dementor','hippogriff',
                'horcrux','invisibility','wand','broomstick']
    palavra_sorteada = escolher_palavra(palavras)
    palavra_escondida = '-' * len(palavra_sorteada)
    letras_adivinhadas = []
    letras_digitadas = []
    max_tentativas = 6

    print('Welcome to the hangman game of Harry Potter world.') #Bem vindo ao jogo de forca do mundo Harry Potter.

    while True:
        print(palavra_escondida, '[Word length: ', len(palavra_escondida), 'letters]') #Tamanho da Palavra: X Letras
        letra = input('Guess a letter: ').lower() #Adivinhe uma letra:

        if len(letra) > 1:
            print('Type only one letter at a time.') #Digite apenas uma letra de cada vez
            continue

        if len(letra) == 0:
            print('Type a letter.') #Digite uma letra
            continue

        if letra in letras_digitadas:
            print('You have already typed that letter. Please try another one.') #Você já digitou essa letra. Por favor, tente outra.
            continue
        else:
            letras_digitadas.append(letra)

        palavra_escondida, letras_adivinhadas, tentativa_perdida = jogada(letras_adivinhadas, letra, palavra_sorteada, palavra_escondida)

        if tentativa_perdida:
            max_tentativas -= 1
            print(f'Letter not found. You have {max_tentativas} more tries') #Letra não encontrada. Você tem mais X tentativas

        if palavra_escondida == palavra_sorteada:
            print(f'Congratulations, you got the word \"{palavra_sorteada.upper()}\" right!') # Parabéns, você acertou
            break
        elif max_tentativas == 0:
            print(f'You lost. The word was \"{palavra_sorteada.upper()}\".') #Você perdeu. A palavra era
            break

def escolher_palavra(palavras):
    # Sorteia uma palavra da lista.
    return random.choice(palavras)

def atualizar_palavra_escondida(palavra_sorteada, palavra_escondida, letra):
    # Atualiza a palavra escondida com a letra revelada, mantendo traços para letras não descobertas.

    lista = []
    for i in range(len(palavra_sorteada)):
        if palavra_sorteada[i] == letra:
            lista.append(letra)
        else:
            lista.append(palavra_escondida[i])
    return ''.join(lista)

def jogada(letras_adivinhadas, letra, palavra_sorteada, palavra_escondida):
    #  Processa a jogada do jogador, Retorna: (nova_palavra_escondida, nova_lista_letras_adivinhadas, tentativa_perdida)

    if letra in letras_adivinhadas:
        return palavra_escondida, letras_adivinhadas, False  # letra repetida, não perde tentativa

    letras_adivinhadas.append(letra)

    if letra in palavra_sorteada:
        nova_palavra_escondida = atualizar_palavra_escondida(palavra_sorteada, palavra_escondida, letra)
        return nova_palavra_escondida, letras_adivinhadas, False
    else:
        return palavra_escondida, letras_adivinhadas, True



if __name__ == "__main__":
    main()
