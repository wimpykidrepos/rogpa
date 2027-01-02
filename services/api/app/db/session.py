from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings

settings = get_settings()

# Explicitly use Psycopg 3.
database_url = make_url(settings.database_url).set(drivername="postgresql+psycopg")

# Create the SQLAlchemy engine.
engine = create_engine(
    database_url,
    pool_pre_ping=True,
)

# Create the session factory.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


def get_db() -> Generator[Session, None, None]:
    """Provide a database session and close it after use."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
