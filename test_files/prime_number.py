import pytest
from pyfiles.prime_number import prime_number

@pytest.mark.parametrize('number, expected', [
    (1, False),
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (16, False),
    (17, True),
    (18, False),
    (19, True),
    (20, False)
])
def test_prime_number(number, expected):
    """Test the prime_number function with various inputs."""
    assert prime_number(number) == expected