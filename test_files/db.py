import pytest
from pyfiles.db import DataBase

@pytest.fixture
def db():
    """ Create a fresh instance of Database before each test."""
    database = DataBase()
    yield database # Provide the fixture instance
    database.data.clear()  # Cleanup steps(no need for in-memory, but useful for real db)
    
def test_add_user(db):
    db.add_user("john", "john@gmail.com")
    assert db.get_user("john") == "john@gmail.com"
    
def test_add_duplicate_user(db):
    db.add_user("john", "john@gmail.com")
    with pytest.raises(ValueError, match="User already exists"):
        db.add_user("john", "john@gmail.com")
        
def test_get_user(db):
    db.add_user("jane", "joh@gmail.com")
    db.delete_user("jane")
    assert db.get_user("jane") is None