import pytest

@pytest.mark.parametrize("a, b, expected_sum", [
    (1, 2, 3),
    (3, 4, 7),
    (5, 5, 10),
    (4, 5, 9),
    (11, 9, 20)
])
def test_sum_of_numbers(a, b, expected_sum):
    assert a + b == expected_sum
