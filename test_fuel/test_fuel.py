from fuel import convert, gauge

def main():
    test_convert()
    test_gauge()

def test_convert():
    assert convert("0/4") == "E"
    assert convert("1/4") == "25%"
    assert convert("2/4") == "50%"

def test_gauge():
    assert gauge(0) == "E"
    assert gauge(25) == "25%"
    assert gauge(50) == "50%"
