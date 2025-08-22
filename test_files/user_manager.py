from pyfiles.user_manager import UserManager
import pytest

@pytest.fixture
def user_manager():
    """ Create a fresh instance of user manager before each test."""
    return UserManager()

def test_add_user(user_manager):
    assert user_manager.add_user("abhi", "abhi@gmail.com") == True
    assert user_manager.get_user("abhi") == "abhi@gmail.com"
    
def test_add_duplicate_user(user_manager):
    assert user_manager.add_user("abhi", "abhi@gmail.com")
    with pytest.raises(ValueError):
        assert user_manager.add_user("abhi", "abhi@gmail.com")


