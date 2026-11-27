import clickhouse_connect
from clickhouse_connect.driver.client import Client

from .config import settings


def get_client() -> Client:
    return clickhouse_connect.get_client(
        host=settings.clickhouse_host,
        username=settings.clickhouse_user,
        password=settings.clickhouse_password,
    )