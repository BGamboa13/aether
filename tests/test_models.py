"""Tests for User and RefreshToken models."""
import uuid
from datetime import datetime, timezone, timedelta

import pytest
from sqlalchemy import inspect

from app.models import User, RefreshToken


class TestUserModel:
    """Tests for the User model."""

    def test_user_tablename(self):
        assert User.__tablename__ == "users"

    def test_user_has_required_columns(self):
        columns = {c.name for c in inspect(User).columns}
        expected = {"id", "email", "hashed_password", "is_active", "created_at", "updated_at"}
        assert expected == columns

    def test_user_id_is_uuid_primary_key(self):
        col = inspect(User).columns["id"]
        assert col.primary_key is True

    def test_user_email_is_unique_and_not_nullable(self):
        col = inspect(User).columns["email"]
        assert col.unique is True
        assert col.nullable is False

    def test_user_hashed_password_not_nullable(self):
        col = inspect(User).columns["hashed_password"]
        assert col.nullable is False

    def test_user_is_active_defaults_true(self):
        col = inspect(User).columns["is_active"]
        assert col.default is not None

    def test_user_timestamps_not_nullable(self):
        for name in ("created_at", "updated_at"):
            col = inspect(User).columns[name]
            assert col.nullable is False

    def test_user_has_refresh_tokens_relationship(self):
        rels = inspect(User).relationships
        assert "refresh_tokens" in {r.key for r in rels}

    def test_user_repr(self):
        user = User(email="test@example.com", hashed_password="hashed")
        assert "test@example.com" in repr(user)

    def test_create_user_instance(self, db_session):
        user = User(
            id=uuid.uuid4(),
            email="test@example.com",
            hashed_password="hashedpass123",
        )
        db_session.add(user)
        db_session.flush()
        assert user.id is not None
        assert user.email == "test@example.com"
        assert user.is_active is True

    def test_user_email_uniqueness(self, db_session):
        """Duplicate emails should raise an integrity error."""
        from sqlalchemy.exc import IntegrityError
        user1 = User(id=uuid.uuid4(), email="dupe@example.com", hashed_password="hash1")
        user2 = User(id=uuid.uuid4(), email="dupe@example.com", hashed_password="hash2")
        db_session.add(user1)
        db_session.flush()
        db_session.add(user2)
        with pytest.raises(IntegrityError):
            db_session.flush()


class TestRefreshTokenModel:
    """Tests for the RefreshToken model."""

    def test_refresh_token_tablename(self):
        assert RefreshToken.__tablename__ == "refresh_tokens"

    def test_refresh_token_has_required_columns(self):
        columns = {c.name for c in inspect(RefreshToken).columns}
        expected = {"id", "token", "user_id", "expires_at", "revoked", "created_at"}
        assert expected == columns

    def test_refresh_token_id_is_uuid_primary_key(self):
        col = inspect(RefreshToken).columns["id"]
        assert col.primary_key is True

    def test_refresh_token_token_is_unique_and_not_nullable(self):
        col = inspect(RefreshToken).columns["token"]
        assert col.unique is True
        assert col.nullable is False

    def test_refresh_token_user_id_is_foreign_key(self):
        col = inspect(RefreshToken).columns["user_id"]
        assert col.nullable is False
        fk = list(col.foreign_keys)
        assert len(fk) == 1
        assert "users.id" in str(fk[0])

    def test_refresh_token_revoked_defaults_false(self):
        col = inspect(RefreshToken).columns["revoked"]
        assert col.default is not None

    def test_refresh_token_has_user_relationship(self):
        rels = inspect(RefreshToken).relationships
        assert "user" in {r.key for r in rels}

    def test_refresh_token_repr(self):
        uid = uuid.uuid4()
        token = RefreshToken(token="abc", user_id=uid, expires_at=datetime.now(timezone.utc))
        assert str(uid) in repr(token)

    def test_create_refresh_token(self, db_session):
        user = User(id=uuid.uuid4(), email="tokenuser@example.com", hashed_password="hash")
        db_session.add(user)
        db_session.flush()

        token = RefreshToken(
            id=uuid.uuid4(),
            token="unique-refresh-token",
            user_id=user.id,
            expires_at=datetime.now(timezone.utc) + timedelta(days=7),
        )
        db_session.add(token)
        db_session.flush()
        assert token.id is not None
        assert token.revoked is False

    def test_cascade_delete(self, db_session):
        """Deleting a user should delete their refresh tokens."""
        user = User(id=uuid.uuid4(), email="cascade@example.com", hashed_password="hash")
        db_session.add(user)
        db_session.flush()

        token = RefreshToken(
            id=uuid.uuid4(),
            token="cascade-token",
            user_id=user.id,
            expires_at=datetime.now(timezone.utc) + timedelta(days=7),
        )
        db_session.add(token)
        db_session.flush()

        db_session.delete(user)
        db_session.flush()

        remaining = db_session.query(RefreshToken).filter_by(token="cascade-token").first()
        assert remaining is None


class TestModelExports:
    """Tests for models __init__.py exports."""

    def test_user_exported_from_models(self):
        from app.models import User as ExportedUser
        assert ExportedUser is User

    def test_refresh_token_exported_from_models(self):
        from app.models import RefreshToken as ExportedToken
        assert ExportedToken is RefreshToken
