from common.models import User

class UserManagementComponent:
    def __init__(self):
        self._users = {}

    def register_user(self, user_id, username, email):
        if user_id in self._users:
            raise ValueError("User already exists")
        new_user = User(user_id, username, email)
        self._users[user_id] = new_user
        print(f"User '{username}' registered.")
        return new_user

    def get_user(self, user_id):
        user = self._users.get(user_id)
        if not user:
            raise ValueError("User not found")
        return user