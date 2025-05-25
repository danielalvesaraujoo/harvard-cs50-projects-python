from plates import is_valid

def main():
    test_muitos_caracteres()
    test_letra_apos_numero()
    test_inicio_numeros()
    test_numeros()
    test_caracteres()


def test_muitos_caracteres():
    assert is_valid("Abcdef123456") == False
    assert is_valid("Abcdefghijklm") == False
    assert is_valid("A") == False
    assert is_valid("AB") == True

def test_letra_apos_numero():
    assert is_valid("ABC123D") == False
    assert is_valid("ABC123") == True
    assert is_valid("abx45z") == False

def test_inicio_numeros():
    assert is_valid("123DE") == False
    assert is_valid("456ab1") == False

def test_numeros():
    #assert is_valid("abc0123") == False
    assert is_valid("123456") == False
    assert is_valid("CS50") == True
    assert is_valid("CS05") == False

def test_caracteres():
    assert is_valid("???") == False
    assert is_valid("AB5.14") == False
    assert is_valid(" AB14") == False
