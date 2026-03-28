from config.base import settings
from config.kafka_config import KafkaConfig

kafka_config = KafkaConfig(**settings.dict())
