class User():
    def __init__(self, username):
        self.username = username
    def addUser(self):
        print(f"{self.username} added")
    def renameUser(self,new_name):
        print(f"{self.username} renamed to {new_name}")



