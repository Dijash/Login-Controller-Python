from user import User

class System:
    def __init__(self):
        self.user = []
    def addUser(self, username):
        user = User(username)
        self.user.append(user)
        print(f"{username} added Successfully")
    def deleteUser(self, username):
        for user in self.user:
            if user.username == username:
                self.user.remove(user)
                print(f"{username} is removed")
                return
            else:
                print(f"{username} not found")
        
    def rename_user(self, old_name, new_name):
        for user in self.user:
            if user.username == old_name:
                user.username = new_name
                print(old_name + " renamed to " + new_name)
                return
        print("User not found")        