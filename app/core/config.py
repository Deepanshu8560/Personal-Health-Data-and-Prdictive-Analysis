from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Personal Health Dashboard"
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str = "sqlite:///./data/health.db"
    
    class Config:
        case_sensitive = True

settings = Settings()
