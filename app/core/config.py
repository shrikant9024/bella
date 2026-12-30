from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env",extra="ignore")
    
    mongo_uri : str 
    mongo_db_name : str
    log_level:str="INFO"
    redis_port : str
    jwt_secret : str 
    
    
    
    

settings = Settings()