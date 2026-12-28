import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy.orm import Session, sessionmaker

from app.infrastructure.database import session as app_session
from app.infrastructure.database.session import engine


@pytest.fixture(scope="session")
def migrated_database():
    """Test database migrated to the head, as on a deployment."""
    command.upgrade(Config("alembic.ini"), "head")


@pytest.fixture
def connection(database):
    """Connection in a transaction that is rolled back after the test."""
    with engine.connect() as connection:
        transaction = connection.begin()
        yield connection
        transaction.rollback()


@pytest.fixture
def db(connection):
    """Session of the test; its commits only release savepoints."""
    with Session(
        connection,
        autoflush=False,
        join_transaction_mode="create_savepoint",
    ) as session:
        yield session


@pytest.fixture
def app_sessions(connection, monkeypatch):
    """
    Every session the application opens, in the middleware as well as in the
    endpoints, runs in the transaction of the test.
    """
    monkeypatch.setattr(
        app_session,
        "session_local",
        sessionmaker(
            connection,
            autoflush=False,
            join_transaction_mode="create_savepoint",
        ),
    )
