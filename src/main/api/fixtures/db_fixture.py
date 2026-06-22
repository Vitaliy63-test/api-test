import pytest
from src.main.api.db.engine import SessionLocal, engine
from src.main.api.db.db_manager import DbManager

@pytest.fixture(scope="function")
def db_session():
    connection = engine.connect()
    transaction = connection.begin()
    session = SessionLocal(bind=connection)
    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()

@pytest.fixture
def db_manager(db_session):
    return DbManager(db_session)