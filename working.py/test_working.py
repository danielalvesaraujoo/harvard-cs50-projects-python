from working import convert
import pytest

def main():
    test_erro()
    test_correto()

def test_erro():
    with pytest.raises(ValueError):
        convert("9 AM - 9 PM")
    with pytest.raises(ValueError):
        convert("9:00 AM - 9:00 PM")
    with pytest.raises(ValueError):
        convert("13 PM to 17 PM")
    with pytest.raises(ValueError):
        convert("09:60 AM to 09:60 PM")


def test_correto():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("10 AM to 8:50 PM") == "10:00 to 20:50"
    assert convert("10:30 PM to 8 AM") == "22:30 to 08:00"







