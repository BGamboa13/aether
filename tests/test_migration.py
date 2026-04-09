"""Tests for Alembic migration structure."""
import importlib
import os

import pytest


class TestMigrationStructure:
    """Verify migration files are properly structured."""

    def test_alembic_ini_exists(self):
        assert os.path.isfile("alembic.ini")

    def test_alembic_env_exists(self):
        assert os.path.isfile("alembic/env.py")

    def test_initial_migration_exists(self):
        assert os.path.isfile("alembic/versions/001_initial_schema.py")

    def test_initial_migration_has_upgrade_downgrade(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "migration_001",
            "alembic/versions/001_initial_schema.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        assert hasattr(mod, "upgrade")
        assert hasattr(mod, "downgrade")
        assert callable(mod.upgrade)
        assert callable(mod.downgrade)

    def test_initial_migration_revision(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "migration_001",
            "alembic/versions/001_initial_schema.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        assert mod.revision == "001_initial_schema"
        assert mod.down_revision is None
