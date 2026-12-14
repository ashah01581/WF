#""Bigquery client creation and record serialization."
2
5
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
import datetime import decimal
from typing import Any from google.cloud import bigquery
def get bigquery_client(location: str | None = None) -> bigquery.Client:
return bigquery.Client (location-location)
def serialize bigquery_record(record: dict[str, Any]) -> dict[str, Any]:
" Convert a BigQuery record to JSON-compatible values.. return (key: _serialize bigquery_value(value) for key, value in record.items())
def serialize bigquery_value(value: Any) > Any:
if isinstance(value, (datetime.date, datetime.datetime)):
return value.isoformat ()
if isinstance(value, decimal.Decimal):
return str(value)
if isinstance(value, bytes):
return value.decode("utf-8", errors-"replace")
if isinstance(value, dict):
return {key: _serialize_bigquery_value(item) for key, item in value.items()}
if isinstance(value, (list, tuple)):
return [serialize_bigquery_value(item) for item in value]
return value

