"""Tests for database configuration module."""
from unittest.mock import patch, MagicMock

import pytest


class TestDatabaseModule:
    """Tests for src/app/database.py."""

    def test_base_is_declarative_base(self):
        """Base should be a SQLAlchemy declarative base."""
        from app.database import Base
        assert hasattr(Base, "metadata")
        assert hasattr(Base, "registry")  # declarative base classes have a registry

    def test_session_local_is_sessionmaker(self):
        """SessionLocal should be a sessionmaker instance."""
        from app.database import SessionLocal
        session = SessionLocal()
        try:
            assert session is not None
            assert hasattr(session, "query")
            assert hasattr(session, "commit")
            assert hasattr(session, "rollback")
        finally:
            session.close()

    def test_engine_exists(self):
        """Engine should be created."""
        from app.database import engine
        assert engine is not None
        assert hasattr(engine, "connect")
