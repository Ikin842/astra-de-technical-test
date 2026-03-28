from services.mysql_svc import MySQLService
from services.postgres_svc import PostgresService
from config.base import settings

mysql_svc = MySQLService(**settings.dict())
postgres_svc = PostgresService(**settings.dict())
