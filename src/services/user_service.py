"""User service module."""

from src.models.user import User
from src.utils.validators import is_valid_email


class UserService:
    """Manages user accounts."""

    def __init__(self):
        self._users = {}

    def register(self, username, email, age=None):
        """Register a new user."""
        if username in self._users:
            raise ValueError(f"Username '{username}' is already taken")
        if not is_valid_email(email):
            raise ValueError(f"Invalid email: {email}")
        user = User(username=username, email=email, age=age)
        self._users[username] = user
        return user

    def get_user(self, username):
        """Get a user by username."""
        if username not in self._users:
            raise KeyError(f"User '{username}' not found")
        return self._users[username]

    def delete_user(self, username):
        """Delete a user."""
        if username not in self._users:
            raise KeyError(f"User '{username}' not found")
        del self._users[username]

    def list_users(self):
        """List all users."""
        return list(self._users.values())

    def get_active_users(self):
        """Get all active users."""
        return [u for u in self._users.values() if u.is_active]

    def get_inactive_users(self):
        """Get all inactive users."""
        return [u for u in self._users.values() if not u.is_active]

    def deactivate_user(self, username):
        """Deactivate a user."""
        user = self.get_user(username)
        user.deactivate()

    def activate_user(self, username):
        """Activate a user."""
        user = self.get_user(username)
        user.activate()

    def assign_role(self, username, role):
        """Assign a role to a user."""
        user = self.get_user(username)
        user.add_role(role)

    def revoke_role(self, username, role):
        """Revoke a role from a user."""
        user = self.get_user(username)
        user.remove_role(role)

    def get_users_by_role(self, role):
        """Get all users with a specific role."""
        return [u for u in self._users.values() if u.has_role(role)]

    def update_email(self, username, new_email):
        """Update a user's email."""
        if not is_valid_email(new_email):
            raise ValueError(f"Invalid email: {new_email}")
        user = self.get_user(username)
        user.update_email(new_email)

    @property
    def user_count(self):
        """Get total number of users."""
        return len(self._users)

    def search_users(self, query):
        """Search users by username prefix."""
        return [u for u in self._users.values() if u.username.lower().startswith(query.lower())]
