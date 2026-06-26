"""Comprehensive tests for User model."""

import pytest

from src.models.user import User


class TestUserInit:
    def test_create_user_basic(self):
        user = User("john", "john@example.com")
        assert user.username == "john"
        assert user.email == "john@example.com"
        assert user.age is None
        assert user.is_active is True

    def test_create_user_with_age(self):
        user = User("jane", "jane@example.com", age=25)
        assert user.age == 25

    def test_invalid_username(self):
        with pytest.raises(ValueError):
            User("", "email@example.com")
        with pytest.raises(ValueError):
            User(None, "email@example.com")

    def test_invalid_email(self):
        with pytest.raises(ValueError):
            User("user", "")
        with pytest.raises(ValueError):
            User("user", None)

    def test_invalid_age(self):
        with pytest.raises(ValueError):
            User("user", "user@example.com", age=-1)
        with pytest.raises(ValueError):
            User("user", "user@example.com", age="twenty")


class TestUserRoles:
    def test_add_role(self):
        user = User("admin", "admin@example.com")
        user.add_role("admin")
        assert user.has_role("admin") is True

    def test_add_multiple_roles(self):
        user = User("user", "user@example.com")
        user.add_role("editor")
        user.add_role("viewer")
        assert user.has_role("editor") is True
        assert user.has_role("viewer") is True

    def test_remove_role(self):
        user = User("user", "user@example.com")
        user.add_role("admin")
        user.remove_role("admin")
        assert user.has_role("admin") is False

    def test_remove_nonexistent_role(self):
        user = User("user", "user@example.com")
        with pytest.raises(KeyError):
            user.remove_role("nonexistent")

    def test_add_invalid_role(self):
        user = User("user", "user@example.com")
        with pytest.raises(ValueError):
            user.add_role("")
        with pytest.raises(ValueError):
            user.add_role(None)

    def test_roles_property_returns_frozenset(self):
        user = User("user", "user@example.com")
        user.add_role("admin")
        roles = user.roles
        assert isinstance(roles, frozenset)
        assert "admin" in roles


class TestUserActivation:
    def test_deactivate(self):
        user = User("user", "user@example.com")
        user.deactivate()
        assert user.is_active is False

    def test_activate(self):
        user = User("user", "user@example.com")
        user.deactivate()
        user.activate()
        assert user.is_active is True


class TestUserEmail:
    def test_update_email(self):
        user = User("user", "old@example.com")
        user.update_email("new@example.com")
        assert user.email == "new@example.com"

    def test_update_email_invalid(self):
        user = User("user", "old@example.com")
        with pytest.raises(ValueError):
            user.update_email("")
        with pytest.raises(ValueError):
            user.update_email(None)


class TestUserSerialization:
    def test_to_dict(self):
        user = User("john", "john@example.com", age=30)
        user.add_role("admin")
        d = user.to_dict()
        assert d["username"] == "john"
        assert d["email"] == "john@example.com"
        assert d["age"] == 30
        assert d["is_active"] is True
        assert "admin" in d["roles"]

    def test_from_dict(self):
        data = {
            "username": "jane",
            "email": "jane@example.com",
            "age": 25,
            "is_active": False,
            "roles": ["editor", "viewer"],
        }
        user = User.from_dict(data)
        assert user.username == "jane"
        assert user.email == "jane@example.com"
        assert user.age == 25
        assert user.is_active is False
        assert user.has_role("editor")
        assert user.has_role("viewer")

    def test_from_dict_invalid_type(self):
        with pytest.raises(TypeError):
            User.from_dict("not a dict")

    def test_roundtrip(self):
        user = User("test", "test@example.com", age=20)
        user.add_role("user")
        data = user.to_dict()
        restored = User.from_dict(data)
        assert restored.username == user.username
        assert restored.email == user.email
        assert restored.age == user.age


class TestUserDunder:
    def test_repr(self):
        user = User("john", "john@example.com")
        assert "john" in repr(user)
        assert "john@example.com" in repr(user)

    def test_equality(self):
        user1 = User("john", "john@example.com")
        user2 = User("john", "john@example.com")
        assert user1 == user2

    def test_inequality(self):
        user1 = User("john", "john@example.com")
        user2 = User("jane", "jane@example.com")
        assert user1 != user2

    def test_equality_with_non_user(self):
        user = User("john", "john@example.com")
        assert user != "not a user"
