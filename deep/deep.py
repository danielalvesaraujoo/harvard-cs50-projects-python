
resposta=input("What is the Answer to the Great Question of Life, the Universe, and Everything?")

respostaformatada = resposta.strip().lower()

if respostaformatada == "42" or respostaformatada == "forty-two" or respostaformatada == "forty two":
    print("Yes")
else:
    print("No")
