import os

import pytest

from legacy.app import create_app
from legacy.seed import seed_data


@pytest.fixture(autouse=True)
def test_db(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("DATABASE_PATH", str(db_path))

    # Reload config-dependent modules by creating app after env patch.
    app = create_app()
    app.config.update(TESTING=True)

    seed_data()

    yield app


@pytest.fixture
def client(test_db):
    return test_db.test_client()
