from aiogram.types import BotCommand

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    BOT_TOKEN: str
    
    ADMIN: str
    
    USER_DB: str
    PASSWORD_DB: str
    NAME_DB: str
    HOST_DB: str
    PORT_DB: str

    OPENAI_API_KEY: str
    OPENAI_MODEL: str
    HISTORY_LIMIT: int

    PROXY: str
    USE_PROXY: bool

    SYSTEM_PROMPT: str = "Ты — полезный ассистент. Отвечай кратко и по делу на русском языке."

    USER_COMMANDS: list[BotCommand] = [
        BotCommand(command="start", description="Начать работу с ботом"),
        BotCommand(command="reset", description="Очистить историю диалога"),
    ]
    
    ADMIN_COMMANDS: list[BotCommand] = [
        BotCommand(command="start", description="Начать работу с ботом"),
        BotCommand(command="reset", description="Очистить историю диалога"),
        BotCommand(command='admin', description='🔧 Админ-панель'),
    ]
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    
    @property
    def ADMIN_LIST(self) -> list[int]:
        return [int(a.strip()) for a in self.ADMIN.split(",") if a.strip().isdigit()]

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql+asyncpg://{self.USER_DB}:{self.PASSWORD_DB}"
            f"@{self.HOST_DB}:{self.PORT_DB}/{self.NAME_DB}"
        )


cfg = Settings()
