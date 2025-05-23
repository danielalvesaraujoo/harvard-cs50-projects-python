from twttr.twttr import shorten

def main():
    test_shorten()

def test_shorten():
    assert shorten("daniel") == "dnl"
