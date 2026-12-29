from pathlib import Path

from alembic.config import Config
from alembic.script import ScriptDirectory

PROJECT_ROOT = Path(__file__).resolve().parents[2]
ALEMBIC_CONFIG = PROJECT_ROOT / "services" / "api" / "alembic.ini"


def test_migration_configuration_and_baseline() -> None:
    """Verify Alembic configuration and initial migration discovery."""
    config = Config(str(ALEMBIC_CONFIG))
    script_directory = ScriptDirectory.from_config(config)

    revisions = script_directory.get_revisions("head")

    assert len(revisions) == 1

    baseline = revisions[0]
    assert baseline.down_revision is None
    assert callable(baseline.module.upgrade)
    assert callable(baseline.module.downgrade)
