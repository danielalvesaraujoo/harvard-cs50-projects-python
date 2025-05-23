from twttr.twttr import shorten

def test_shorten():
    assert shorten("daniel") == "dnl"
