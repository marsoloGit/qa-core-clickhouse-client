# Quality Assurance Common Clickhouse client

This package is a base class for working with Clickhouse database in python.

## Installation

To install library:
```bash
pip install qa-core-clickhouse-client
```

## Quickstart
Inherit your own class from `DBBaseClient` and implement query methods
```python
from qa_core_common.database import DBBaseClient


class ClickhouseDBClient(DBBaseClient):

    @allure.step('Get header server name')
    def get_header_server_name(self):
        query = """select header_server_name from applied_ticks limit 1"""
        return self.execute(query, (uuid,), exp_rowcount=1)[0]
```


Initialize and pass a connection to the client, connect to database and make a query:

```python
from qa_core_common.database.config import DBConfig
from qa_core_clickhouse_client.connection import ClickhouseDBConnection


conf = {
    'name': 'clickhouse',
    'database': 'research',
    'host': 'clickhouse-datahub.test.env',
    'port': 9000,
    'secrets': {
        'username': '******',
        'password': '******',
    }
}
config = DBConfig(**_config)
connection = ClickhouseDBConnection(config=config)
with ClickhouseDBClient(connection=connection).connection() as client:
    header_server_name = client.get_header_server_name()['header_server_name]
# >> header_server_name
# >> Real16
```

To create a pydantic model from response just pass parser callable object:
```python
from datetime import datetime
from typing import Optional

import allure
from pydantic import BaseModel
from qa_core_common.database import DBBaseClient



class ServerModel(BaseModel):
    header_server_name: str


class ClickhouseDBClient(DBBaseClient):
    @allure.step('Get header server name')
    def get_header_server_name(self):
        query = """select header_server_name from applied_ticks limit 1"""
        return self.execute(query, (uuid,), exp_rowcount=1, parser=ServerModel.parse_obj)[0]
```
and then send query
```python
header_server_name = client.get_header_server_name()
# ServerModel(header_server_name='Real16')

print(header_server_name.header_server_name)
# >> 'Real16'
```


## Allure support
The package uses the [qa-core-common](https://git.exness.io/qa-core/libs/qa-core-common) package for integration with `Allure`.
