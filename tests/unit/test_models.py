from app.db.base import Base
from app.db.models import Chunk, Conversation
from pgvector.sqlalchemy import Vector


def test_all_models_are_registered() -> None:
    """Verify that all 13 database tables are registered."""
    expected_tables = {
        "users",
        "services",
        "opening_hours",
        "documents",
        "chunks",
        "conversations",
        "messages",
        "proposals",
        "bookings",
        "tickets",
        "jobs",
        "traces",
        "audit_logs",
    }

    assert set(Base.metadata.tables.keys()) == expected_tables


def test_chunk_has_vector_embedding() -> None:
    """Verify that chunks use the pgvector column type."""
    assert isinstance(Chunk.__table__.c.embedding.type, Vector)


def test_conversation_relationships() -> None:
    """Verify conversation relationships."""
    assert Conversation.messages.property.back_populates == "conversation"
    assert Conversation.proposals.property.back_populates == "conversation"
