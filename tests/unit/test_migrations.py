from pathlib import Path

from alembic.config import Config
from alembic.script import ScriptDirectory

PROJECT_ROOT = Path(__file__).resolve().parents[2]
ALEMBIC_CONFIG = PROJECT_ROOT / "services" / "api" / "alembic.ini"


def test_migration_configuration_and_history() -> None:
    """Verify Alembic configuration and migration history."""
    config = Config(str(ALEMBIC_CONFIG))
    script_directory = ScriptDirectory.from_config(config)

    head = script_directory.get_revision("head")

    assert head is not None
    assert callable(head.module.upgrade)
    assert callable(head.module.downgrade)

    baseline = script_directory.get_revision(head.down_revision)

    assert baseline is not None
    assert baseline.down_revision is None
    assert callable(baseline.module.upgrade)
    assert callable(baseline.module.downgrade)
