from numb3rs import validate

def main():
    test_formato()
    test_ips()


def test_formato():
    assert validate(r"1.1.1.1") == True
    assert validate(r"1.1.1") == False
    assert validate(r"1.1") == False
    assert validate(r"1") == False

def test_ips():
    assert validate(r"192.168.0.1") == True
    assert validate(r"255.255.255.255") == True
    assert validate(r"300.1.1.1") == False
    assert validate(r"1.300.1.1") == False
    assert validate(r"1.1.300.1") == False
    assert validate(r"1.1.1.300") == False

if __name__ == "__main__":
    main()
