from main import get_weather, add, divide
import pytest

def test_get_weather():
    
    assert get_weather(20) == 'Cold'
    assert get_weather(30) == 'Hot'
    
def test_add():
    assert add(2, 3)    == 5
    assert add(-1, 1)   == 0
    assert add(0, 0)    == 0
    
def test_divide():
    with pytest.raises(ValueError, match='Cannot divide by Zero'):
        divide(2, 0)