from twttr import shorten

def main():
    test_shorten()

def test_maiusculas_minusculas():
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("twitter") == "twttr"
    assert shorten("TwITter") == "TwTtr"
