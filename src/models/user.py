"""User model module."""


class User:
    """Represents a user in the system."""

    def __init__(self, username, email, age=None):
        if not username or not isinstance(username, str):
            raise ValueError("Username must be a non-empty string")
        if not email or not isinstance(email, str):
            raise ValueError("Email must be a non-empty string")
        if age is not None and (not isinstance(age, int) or age < 0):
            raise ValueError("Age must be a non-negative integer")

        self.username = username
        self.email = email
        self.age = age
        self.is_active = True
        self._roles = set()

    def add_role(self, role):
        """Add a role to the user."""
        if not isinstance(role, str) or not role:
            raise ValueError("Role must be a non-empty string")
        self._roles.add(role)

    def remove_role(self, role):
        """Remove a role from the user."""
        if role not in self._roles:
            raise KeyError(f"Role '{role}' not found")
        self._roles.discard(role)

    def has_role(self, role):
        """Check if user has a specific role."""
        return role in self._roles

    @property
    def roles(self):
        """Return a frozenset of user roles."""
        return frozenset(self._roles)

    def deactivate(self):
        """Deactivate the user account."""
        self.is_active = False

    def activate(self):
        """Activate the user account."""
        self.is_active = True

    def update_email(self, new_email):
        """Update the user's email."""
        if not new_email or not isinstance(new_email, str):
            raise ValueError("Email must be a non-empty string")
        self.email = new_email

    def to_dict(self):
        """Convert user to dictionary representation."""
        return {
            "username": self.username,
            "email": self.email,
            "age": self.age,
            "is_active": self.is_active,
            "roles": list(self._roles),
        }

    @classmethod
    def from_dict(cls, data):
        """Create a User from a dictionary."""
        if not isinstance(data, dict):
            raise TypeError("Input must be a dictionary")
        user = cls(
            username=data.get("username", ""),
            email=data.get("email", ""),
            age=data.get("age"),
        )
        user.is_active = data.get("is_active", True)
        for role in data.get("roles", []):
            user.add_role(role)
        return user

    def __repr__(self):
        return f"User(username='{self.username}', email='{self.email}')"

    def __eq__(self, other):
        if not isinstance(other, User):
            return False
        return self.username == other.username and self.email == other.email
