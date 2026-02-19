from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # App Configuration
    app_name: str = "AgenticAscent"
    debug: bool = True
    host: str = "0.0.0.0"
    port: int = 8000

    # Twilio Configuration
    twilio_account_sid: str
    twilio_auth_token: str
    twilio_whatsapp_number: str

    # Supabase Configuration
    supabase_url: str
    supabase_key: str

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings():
    return Settings()