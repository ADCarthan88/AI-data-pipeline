import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    open_api_key: str = os.getenv("OPENAI_API_KEY")
    snowflake_account: str = os.getenv("SNOWFLAKE_ACCOUNT")
    snowflake_user: str = os.getenv("SNOWFLAKE_USER")
    snowflake_password: str = os.getenv("SNOWFLAKE_PASSWORD")
    snowflake_warehouse: str = os.getenv("SNOWFLAKE_WAREHOUSE")
    snowflake_database: str = os("SNOWFLAKE_DATABASE")
    snowflake_schema: str = os.getenv("SNOWFLAKE_SCHEMA")
    snowflake_token: str = os.getenv("SNOWFLAKE_TOKEN")
    snowflake_channel: str = os.getenv("SNOWFLAKE_CHANNEL")

settings = Settings()