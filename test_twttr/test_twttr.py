from twttr import shorten

def main():
    test_maiusculas_minusculas()
    test_numeros()
    test_pontuacao()

def test_maiusculas_minusculas():
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("twitter") == "twttr"
    assert shorten("TwITter") == "TwTtr"

def test_numeros():
    assert shorten("123456789") == "123456789"

def test_pontuacao():
    assert shorten(".?,!") == ".?,!"
