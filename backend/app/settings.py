import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv('DATABASE_URL', 'postgresql://postgres:postgres@localhost:5432/obstetrics')
    SECRET_KEY: str = os.getenv('SECRET_KEY', 'supersecret')
    ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

settings = Settings()

class Config:
    env_file = '.env'
    env_file_encoding = 'utf-8'
