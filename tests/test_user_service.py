"""Comprehensive tests for UserService."""

import pytest

from src.services.user_service import UserService


@pytest.fixture
def service():
    return UserService()


@pytest.fixture
def populated_service():
    svc = UserService()
    svc.register("alice", "alice@example.com", age=30)
    svc.register("bob", "bob@example.com", age=25)
    svc.register("charlie", "charlie@example.com", age=35)
    return svc


class TestRegister:
    def test_register_user(self, service):
        user = service.register("newuser", "newuser@example.com", age=22)
        assert user.username == "newuser"
        assert user.email == "newuser@example.com"
        assert user.age == 22
        assert service.user_count == 1

    def test_register_duplicate_username(self, service):
        service.register("alice", "alice@example.com")
        with pytest.raises(ValueError, match="already taken"):
            service.register("alice", "alice2@example.com")

    def test_register_invalid_email(self, service):
        with pytest.raises(ValueError, match="Invalid email"):
            service.register("user", "not-an-email")


class TestGetUser:
    def test_get_existing_user(self, populated_service):
        user = populated_service.get_user("alice")
        assert user.username == "alice"

    def test_get_nonexistent_user(self, service):
        with pytest.raises(KeyError):
            service.get_user("nobody")


class TestDeleteUser:
    def test_delete_user(self, populated_service):
        populated_service.delete_user("bob")
        assert populated_service.user_count == 2
        with pytest.raises(KeyError):
            populated_service.get_user("bob")

    def test_delete_nonexistent_user(self, service):
        with pytest.raises(KeyError):
            service.delete_user("nobody")


class TestListUsers:
    def test_list_users(self, populated_service):
        users = populated_service.list_users()
        assert len(users) == 3

    def test_list_empty(self, service):
        assert service.list_users() == []


class TestActiveInactive:
    def test_get_active_users(self, populated_service):
        active = populated_service.get_active_users()
        assert len(active) == 3

    def test_get_inactive_users(self, populated_service):
        populated_service.deactivate_user("bob")
        inactive = populated_service.get_inactive_users()
        assert len(inactive) == 1
        assert inactive[0].username == "bob"

    def test_deactivate_user(self, populated_service):
        populated_service.deactivate_user("alice")
        user = populated_service.get_user("alice")
        assert user.is_active is False

    def test_activate_user(self, populated_service):
        populated_service.deactivate_user("alice")
        populated_service.activate_user("alice")
        user = populated_service.get_user("alice")
        assert user.is_active is True


class TestRoles:
    def test_assign_role(self, populated_service):
        populated_service.assign_role("alice", "admin")
        user = populated_service.get_user("alice")
        assert user.has_role("admin")

    def test_revoke_role(self, populated_service):
        populated_service.assign_role("alice", "admin")
        populated_service.revoke_role("alice", "admin")
        user = populated_service.get_user("alice")
        assert not user.has_role("admin")

    def test_get_users_by_role(self, populated_service):
        populated_service.assign_role("alice", "admin")
        populated_service.assign_role("bob", "admin")
        admins = populated_service.get_users_by_role("admin")
        assert len(admins) == 2


class TestUpdateEmail:
    def test_update_email(self, populated_service):
        populated_service.update_email("alice", "newalice@example.com")
        user = populated_service.get_user("alice")
        assert user.email == "newalice@example.com"

    def test_update_email_invalid(self, populated_service):
        with pytest.raises(ValueError, match="Invalid email"):
            populated_service.update_email("alice", "bad-email")


class TestSearchUsers:
    def test_search_users(self, populated_service):
        results = populated_service.search_users("al")
        assert len(results) == 1
        assert results[0].username == "alice"

    def test_search_case_insensitive(self, populated_service):
        results = populated_service.search_users("AL")
        assert len(results) == 1

    def test_search_no_results(self, populated_service):
        results = populated_service.search_users("xyz")
        assert results == []


class TestUserCount:
    def test_user_count(self, populated_service):
        assert populated_service.user_count == 3

    def test_user_count_empty(self, service):
        assert service.user_count == 0
