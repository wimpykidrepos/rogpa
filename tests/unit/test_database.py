from unittest.mock import MagicMock, patch

from app.db.session import SessionLocal, engine, get_db


def test_database_engine_configuration() -> None:
    """Verify database engine and session factory configuration."""
    assert engine.url.drivername == "postgresql+psycopg"
    assert engine.pool._pre_ping is True

    assert SessionLocal.kw["bind"] is engine
    assert SessionLocal.kw["autoflush"] is False
    assert SessionLocal.kw["autocommit"] is False


def test_get_db_closes_session() -> None:
    """Verify that database sessions are closed after use."""
    mock_session = MagicMock()

    with patch("app.db.session.SessionLocal", return_value=mock_session):
        db_generator = get_db()
        session = next(db_generator)

        assert session is mock_session

        db_generator.close()

        mock_session.close.assert_called_once()
