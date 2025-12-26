class User:
    def __init__(self, username, email):
        if len(username) <= 3 or not username.isalnum():
            raise ValueError("Неверное имя пользователя")
        if "@" not in email:
            raise ValueError("Неверный email")

        self.username = username
        self.email = email


user = User("user123", "user@mail.com")
print(user.username, user.email)
