from um import count
import pytest

def main():
    test_erro()
    test_correto()

def test_erro():
    with pytest.raises(ValueError):
        count("um")

def test_correto():
    assert count("um") == 1
    assert count("um?") == 1
    assert count("Um, thanks for the album.") == 1
    assert count("Um, thanks, um...") == 2








