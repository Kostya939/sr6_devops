import pytest
from app import add, is_even


# --- Тест для add ---
def test_add_simple():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(10, 5) == 15


# --- Параметризований тест для is_even ---
@pytest.mark.parametrize("value, expected", [
    (2, True),
    (3, False),
    (10, True),
    (17, False),
])
def test_is_even(value, expected):
    assert is_even(value) == expected


# --- Фікстура ---
@pytest.fixture
def sample_numbers():
    return [2, 4, 6]


# --- Тест з фікстурою ---
def test_all_even(sample_numbers):
    for n in sample_numbers:
        assert is_even(n)


