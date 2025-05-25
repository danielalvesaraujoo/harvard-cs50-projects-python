from bank import value

def main():
    test_minusculo()
    test_maiusculo()
    test_nulo()

def test_minusculo():
    assert value("hello") == 0
    assert value("hi world") == 20
    assert value("ola") == 100

def test_maiusculo():
    assert value("HELLO") == 0
    assert value("HI WOLRD") == 20
    assert value("OLA") == 100

def test_nulo():
     assert value("") == 100


