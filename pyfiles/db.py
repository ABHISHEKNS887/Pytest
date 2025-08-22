class DataBase:
    """ Simulates a basic user database. """
    def __init__(self) -> None:
        self.data = {} # Simulates a simple in-memory database
        
    def add_user(self, username: str, email: str) -> bool:
        """ Adds a user to the database. """
        if username in self.data:
            raise ValueError("User already exists")
        self.data[username] = email
        return True
    
    def get_user(self, username: str):
        """ Retrieves a user's email from the database. """
        return self.data.get(username)
        
    def delete_user(self, username: str) -> bool:
        """ Deletes a user from the database. """
        if username in self.data:
            del self.data[username]
            return True
        return False
    