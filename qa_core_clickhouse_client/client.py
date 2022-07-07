from clickhouse_driver import connect
from clickhouse_driver.connection import Connection
from clickhouse_driver.errors import Error
from qa_core_common.database import DBBaseClient


class ClickHouseDBClient(DBBaseClient):
    """Base class to work with ClickHouse database"""

    _conn: Connection
    _QUERY_EXCEPTION = Error

    def _init_connection(self) -> Connection:
        return connect(
            host=self._conf.host,
            user=self._conf.secrets.username,
            password=self._conf.secrets.password,
            port=self._conf.port,
            database=self._conf.database,
        )

    def _execute_cursor(self, cursor, query, params):
        cursor.execute(operation=query, parameters=params)
