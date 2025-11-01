# File: snowflake_hook.py
# Location: /plugins/hooks/

from airflow.hooks.base import BaseHook
import snowflake.connector
from config.config import settings

class SnowflakeHook(BaseHook):
    def __init__(self):
        self.connection = None

    def get_conn(self):
        if not self.connection:
            self.connection = snowflake.connector.connect(
                account=settings.snowflake_account,
                user=settings.snowflake_user,
                password=settings.snowflake_password,
                warehouse=settings.snowflake_warehouse,
                database=settings.snowflake_database,
                schema=settings.snowflake_schema
            )
        return self.connection

    def execute_query(self, query, params=None):
        conn = self.get_conn()
        cursor = conn.cursor()
        cursor.execute(query, params or {})
        return cursor.fetchall()

    def insert_data(self, table, data):
        conn = self.get_conn()
        cursor = conn.cursor()
        placeholders = ', '.join(['%s'] * len(data[0]))
        query = f"INSERT INTO {table} VALUES ({placeholders})"
        cursor.executemany(query, data)
        conn.commit()