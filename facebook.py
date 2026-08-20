
class Facebook:
    users = {}

    def __init__(self, name, username, age, gender, psd):
        self.name = name
        self.username = username
        self.age = age
        self.gender = gender
        self.password = psd
        self.friends = []
        self.logged = False

        Facebook.users[username] = self

    @classmethod
    def signup(cls):
        name = input("Enter your Name: ")
        while True:
            username = input("Enter your username: ")
            if username in Facebook.users:
                print("Username already exists, try another one")
                continue
            break
        psd = input("Enter Your Password: ")
        age = input("Enter your age: ")
        gender = input("Enter your gender(Male/Female): ")
        return cls(name, username, age, gender, psd)

    def login(self):
        if self.logged:
            print("Already logged in")
        else:
            user = input("Enter username: ")
            password = input("Enter password: ")
            if user == self.username and password == self.password:
                self.logged = True
                print("Logged in Successfully")
            else:
                print("Invalid Credentials")

    def logout(self):
        if self.logged:
            self.logged = False
            print("Logged out successfully")
        else:
            print("Already logged out")

    def send_friend_request(self, user):
        if self.logged:
            if user not in self.friends:
                self.friends.append(user)
                user.friends.append(self)
                print(f"You and {user.name} are now friends")
            else:
                print("Already friends")
        else:
            print("Login first")

    def unfriend(self, user):
        if self.logged:

            if user in self.friends:
                self.friends.remove(user)
                user.friends.remove(self)
                print(f"You removed {user.name} from friends")
            else:
                print("Not in your friends list")
        else:
            print("Login first")

    def profile(self):
        print(f"\n{self.name}'s Facebook Profile")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Gender : {self.gender}")
        print(f"Friends Count : {len(self.friends)}")

    def view_friends(self):
        if self.logged:
            if not self.friends:
                print("No friends yet")
                return

            for i, friend in enumerate(self.friends):
                print(f"{i} : {friend.name}")

            choice = int(input("Select friend to view profile: "))
            self.friends[choice].profile()
        else:
            print("Login first")


# Creating users
u1 = Facebook.signup()
u2 = Facebook.signup()
u3 = Facebook.signup()
u4 = Facebook.signup()

# Operations
u1.login()
u2.login()

u1.send_friend_request(u2)
u1.send_friend_request(u3)
u1.send_friend_request(u4)

u1.profile()
u1.view_friends()

u2.unfriend(u1)

u3.send_friend_request(u2)
u3.view_friends()