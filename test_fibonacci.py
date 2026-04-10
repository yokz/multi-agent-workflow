import pytest
from fibonacci import fibonacci


def test_zero_terms():
    assert fibonacci(0) == []


def test_one_term():
    assert fibonacci(1) == [0]


def test_two_terms():
    assert fibonacci(2) == [0, 1]


def test_ten_terms():
    assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_negative_raises_value_error():
    with pytest.raises(ValueError):
        fibonacci(-1)


def test_non_integer_raises_type_error():
    with pytest.raises(TypeError):
        fibonacci(1.5)


def test_non_integer_string_raises_type_error():
    with pytest.raises(TypeError):
        fibonacci("5")
