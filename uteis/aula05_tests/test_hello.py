from hello import hello

def test_defalt():
    assert hello("David") == "hello, David"

def test_argument():
    assert hello()  == "hello, world"
