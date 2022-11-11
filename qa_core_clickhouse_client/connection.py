from typing import Type

from clickhouse_driver import connect
from clickhouse_driver.errors import Error
from qa_core_common.database import BaseDBConnection, DBCursorProtocol, QueryParams


class ClickhouseDBConnection(BaseDBConnection):
    @property
    def query_exceptions(self) -> tuple[Type[Exception]]:
        """Default connection exceptions"""
        return (Error,)

    @property
    def is_connected(self) -> bool:
        return self._connection and not self._connection.is_closed

    def open(self) -> None:
        self._connection = connect(
            host=self.config.host,
            user=self.config.secrets.username,
            password=self.config.secrets.password,
            port=self.config.port,
            database=self.config.database,
        )

    def commit(self) -> None:
        """Commit any pending transaction to the database."""
        pass

    def rollback(self) -> None:
        pass

    def execute(self, cursor: DBCursorProtocol, query: str, query_params: QueryParams = None) -> None:
        cursor.execute(operation=query, parameters=query_params)
