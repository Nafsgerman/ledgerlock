from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    anthropic_api_key: str = ""
    tavily_api_key: str = ""
    vonage_application_id: str = ""
    vonage_private_key_path: str = ""
    gradium_api_key: str = ""
    cortea_api_base: str = ""
    cortea_api_key: str = ""
    clickhouse_host: str = "localhost"
    clickhouse_user: str = "ledger"
    clickhouse_password: str = ""


settings = Settings()