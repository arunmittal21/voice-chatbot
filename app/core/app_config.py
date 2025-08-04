import os

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=os.path.join(BASE_DIR, ".env"),
        env_file_encoding="utf-8",
        # populate_by_name = True
    )

    app_env: str = Field(default="local", alias="APP_ENV")
    api_key: str = Field(..., alias="OPENAI_API_KEY")
    model: str = Field(..., alias="MODEL")
    log_level: str = Field(default="info", alias="LOG_LEVEL")



app_settings = AppSettings()  # type: ignore
