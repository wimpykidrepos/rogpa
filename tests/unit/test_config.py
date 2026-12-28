import pytest
from app.core.config import Settings
from pydantic import SecretStr, ValidationError


def test_settings_load_valid_configuration():
    settings = Settings(
        _env_file=None,
        app_name="Rogpa Test",
        app_version="0.1.0",
        app_env="testing",
        database_url="postgresql://test:test@localhost:5432/test_db",
        api_host="127.0.0.1",
        api_port=9000,
        jwt_secret_key="test-secret",
        jwt_access_token_expire_minutes=60,
    )

    assert settings.app_name == "Rogpa Test"
    assert settings.app_version == "0.1.0"
    assert settings.app_env == "testing"
    assert settings.database_url == "postgresql://test:test@localhost:5432/test_db"
    assert settings.api_host == "127.0.0.1"
    assert settings.api_port == 9000
    assert settings.jwt_access_token_expire_minutes == 60
    assert isinstance(settings.jwt_secret_key, SecretStr)


def test_database_url_is_required(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_invalid_app_environment_is_rejected():
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            database_url="postgresql://test:test@localhost:5432/test_db",
            app_env="invalid",
        )


def test_default_values_are_applied(monkeypatch):
    monkeypatch.delenv("APP_ENV", raising=False)

    settings = Settings(
        _env_file=None,
        database_url="postgresql://localhost:5432/test_db",
    )

    assert settings.app_name == "Rogpa"
    assert settings.app_env == "development"


def test_settings_load_from_environment_variables(monkeypatch):
    monkeypatch.setenv("APP_NAME", "Rogpa Environment Test")
    monkeypatch.setenv("APP_ENV", "testing")
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql://test:test@localhost:5432/test_db",
    )
    monkeypatch.setenv("API_PORT", "9000")

    settings = Settings(_env_file=None)

    assert settings.app_name == "Rogpa Environment Test"
    assert settings.app_env == "testing"
    assert settings.api_port == 9000
