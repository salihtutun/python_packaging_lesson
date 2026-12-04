import pytest

from dat561kit import centered_average, count_stop_words, has22, is_prime


@pytest.mark.parametrize("x", [2, 3, 5, 7, 11, 97])
def test_primes(x):
    assert is_prime(x)


@pytest.mark.parametrize("x", [0, 1, 4, 9, 35, 100])
def test_not_primes(x):
    # 4 was wrongly called prime by the original Lab 1 loop: range(2, int(x/2))
    assert not is_prime(x)


def test_centered_average():
    assert centered_average([1, 1, 5, 5, 10, 8, 7]) == 5.2
    assert centered_average([-10, -4, -2, -4, -2, 0]) == -3


def test_centered_average_too_short():
    with pytest.raises(ValueError):
        centered_average([1, 2])


def test_has22():
    assert has22([1, 2, 2])
    assert not has22([1, 2, 1, 2])
    assert not has22([])


def test_count_stop_words():
    assert count_stop_words("The cat and the hat") == {"the": 2, "and": 1}
    assert count_stop_words("cat hat", stop_words={"cat"}) == {"cat": 1}
