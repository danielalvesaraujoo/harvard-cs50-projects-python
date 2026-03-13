🧙‍♂️ Jogo de Adivinhação de Palavras - Edição Harry Potter

📌 Descrição

Este projeto foi desenvolvido como trabalho final do curso Introdução à Programação com Python, parte do programa CS50 oferecido pela Universidade de Harvard.

O jogo é uma versão temática do clássico jogo de adivinhação de palavras, ambientada no mundo mágico de Harry Potter. Totalmente desenvolvido em Python, seu objetivo é reforçar os conceitos de programação aprendidos ao longo do curso, como loops, listas, funções e manipulação de strings.

Além disso, esta versão introduz feedback visual por meio de imagens que mudam de acordo com o progresso do jogador. Essa melhoria aprimora a experiência de jogo, permitindo que os jogadores não apenas interajam pelo terminal, mas também vejam representações visuais do estado do jogo da forca, palpites corretos e resultados de vitória ou derrota.

O projeto demonstra o uso prático de bibliotecas padrão do Python, incluindo os e shutil para manipulação de arquivos e time para controlar o ritmo do jogo. O jogo também demonstra boas práticas de programação, como modularidade de funções, validação de entrada e rastreamento adequado do estado do jogo.

Por meio deste projeto, os jogadores reforçam seus conhecimentos de programação em Python enquanto desfrutam de uma experiência de jogo envolvente e temática, combinando jogabilidade baseada em texto com narrativa visual no universo mágico de Harry Potter.

🎮 Sobre o Jogo

O jogo oferece um desafio simples, porém divertido: adivinhar uma palavra secreta do universo de Harry Potter, uma letra por vez.

Regras Básicas:

A palavra é escolhida aleatoriamente de uma lista selecionada de termos mágicos.

O jogador tem seis chances de errar. Se esse limite for excedido, o jogo termina.

As letras já usadas são rastreadas e exibidas para evitar repetições.

O jogo não diferencia maiúsculas de minúsculas, portanto, letras maiúsculas e minúsculas são tratadas da mesma forma.

O feedback visual é fornecido por meio de imagens armazenadas na pasta "images":

inicio.png – a tela inicial, exibida apenas uma vez no início do jogo.

<img width="651" height="751" alt="inicio" src="https://github.com/user-attachments/assets/a8e61ee4-7830-4a3d-aca8-d2693ff05768" />

forca.png – exibido após o primeiro palpite para indicar o início do jogo da forca.

<img width="651" height="751" alt="forca" src="https://github.com/user-attachments/assets/70da3e21-1cee-4753-b023-b15f50d21549" />

1.png a 6.png – imagens atualizadas que correspondem a cada palpite incorreto.
<img width="1582" height="1219" alt="1a6PNG" src="https://github.com/user-attachments/assets/ed7f9572-43b9-440c-82a7-f29ba5907b1f" />

venceu.png – exibido quando o jogador acerta a palavra.

<img width="651" height="751" alt="venceu" src="https://github.com/user-attachments/assets/d1cd6c33-be05-4a14-bd37-483ae671e4bc" />

Os jogadores devem adivinhar a palavra inteira antes de esgotarem as tentativas incorretas. A combinação da interação via terminal com imagens dinâmicas cria uma experiência mais imersiva em comparação com os jogos de forca tradicionais baseados em texto.

🧠 Palavras do Universo Mágico

As palavras foram cuidadosamente selecionadas do mundo de Harry Potter. Alguns exemplos incluem:

"Harry"

"Hermione"

"Ron"

"Hogwarts"

"Varinha"

"Grifinória"

"Sonserina"

"Patrono"

"Dementador"

"Hipogrifo"

"Horcrux"

"Vassoura mágica"

"Dumbledore"

"Voldemort"

"Draco"

"Invisibilidade"

Essas palavras foram escolhidas não apenas para tornar o jogo divertido, mas também para imergir os jogadores no universo mágico. A lista de palavras é facilmente expansível, permitindo adições futuras como novos personagens, feitiços, objetos mágicos ou criaturas, tornando o jogo mais desafiador e dinâmico ao longo do tempo.

🧾 Como o Código Funciona

O projeto é organizado em funções, o que mantém o código modular, legível e reutilizável. Os principais componentes incluem:

main(): Controla o loop principal do jogo, gerencia as tentativas, valida a entrada do usuário, atualiza a palavra visível e lida com as atualizações de imagem. Garante uma jogabilidade fluida integrando a interação com o terminal e o feedback visual.

choose_word(words): Seleciona aleatoriamente uma palavra da lista fornecida, garantindo um desafio diferente a cada partida.

update_hidden_word(chosen_word, hidden_word, letter): Atualiza a exibição da palavra oculta sempre que uma letra correta é adivinhada.

make_guess(...): Processa cada letra adivinhada pelo jogador, atualizando tanto a exibição da palavra quanto o contador de tentativas.

atualize_imagem(imagem_nome): Copia a imagem correspondente para jogo.png para refletir visualmente o estado atual do jogo.

abrir_imagem_jogo(): Abre a imagem inicial no VS Code apenas uma vez, garantindo que o jogador veja a tela inicial antes de começar a adivinhar.

A validação de entrada garante que apenas caracteres alfabéticos únicos sejam aceitos. As letras já adivinhadas são rastreadas para evitar repetições, melhorando o fluxo do jogo e a experiência do usuário.

▶️ Como jogar

Certifique-se de que o Python 3.x esteja instalado no seu computador.

Execute o arquivo project.py em um terminal ou editor Python.

A palavra oculta será exibida como uma série de traços (por exemplo, --- para uma palavra de 3 letras).
