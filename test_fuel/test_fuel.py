from fuel import convert, gauge
import pytest

def main():
    test_convert()
    test_gauge()
    test_convert_str()

def test_convert():
    assert convert("0/4") == 0
    assert convert("1/4") == 25
    assert convert("2/4") == 50
    assert convert("3/4") == 75
    assert convert("4/4") == 100
    with pytest.raises(ZeroDivisionError):
        convert("4/0")
    with pytest.raises(ValueError):
        convert("4/1")


def test_gauge():
    assert gauge(0) == "E"
    assert gauge(25) == "25%"
    assert gauge(50) == "50%"
    assert gauge(75) == "75%"
    assert gauge(400) == "F"
    assert gauge(1) == "E"
    assert gauge(99) == "F"

def test_convert_str():
    with pytest.raises(ValueError):
        convert("cat")



