from pydantic_settings import BaseSettings

class Config(BaseSettings):

    MYSQL_DATABASE: str
    MYSQL_HOST: str
    MYSQL_PORT: int
    MYSQL_USERNAME: str
    MYSQL_PASSWORD: str

    KAFKA_BOOTSTRAP_SERVER: str
    KAFKA_CONSUMER_TOPIC: str
    KAFKA_GROUP_ID: str
    KAFKA_AUTO_OFFSET_RESET: str
    KAFKA_MAX_POLL_RECORDS: int
    KAFKA_TARGET_TOPIC: str

    POSTGRE_DATABASE: str
    POSTGRE_HOST: str
    POSTGRE_PORT: int
    POSTGRE_USERNAME: str
    POSTGRE_PASSWORD: str

    class Config:
        env_file = '.env'
        env_file_encoding = 'utf-8'

settings = Config()