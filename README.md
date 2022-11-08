# Quality Assurance Common Clickhouse client

This package is a base class for working with Clickhouse database in python.

## Installation

To install library:
```bash
pip install qa-core-clickhouse-client
```

## Quickstart
Inherit your own class from `ClickhouseDBBase` and implement query methods
```python
from qa_core_clickhouse_client import ClickhouseDBBase


class ClickhouseDBClient(ClickhouseDBBase):

    @allure.step('Get header server name')
    def get_header_server_name(self):
        query = """select header_server_name from applied_ticks limit 1"""
        return self._query(query, (uuid,), exp_rowcount=1)[0]
```


Initialize the client, connect to database and make a query:

```python
from qa_core_clickhouse_client import ClickhouseDBConfig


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
config = ClickhouseDBConfig(**_config)
with ClickhouseDBBase(config).connect() as client:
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
from qa_core_clickhouse_client import ClickhouseDBBase


class ServerModel(BaseModel):
    header_server_name: str


@allure.step('Get header server name')
    def get_header_server_name(self):
        query = """select header_server_name from applied_ticks limit 1"""
        return self._query(query, (uuid,), exp_rowcount=1, parser=ServerModel.parse_obj)[0]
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
