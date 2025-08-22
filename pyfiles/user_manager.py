class UserManager:
    
    def __init__(self):
        self.user = {}
        
    def add_user(self, username, emial):
        if username in self.user:
            raise ValueError('User already exist')
        self.user[username] = emial
        return True
    
    def get_user(self, username):
        return self.user.get(username)
        