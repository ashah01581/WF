
store run-scoped strategy artifacts in Bigquery.
Airflow XCom carries only a TableArtifact pointer.
import re
from datetime import UTC, datetime, timedelta from typing import Any, Typeddict
from google.cloud import bigquery from cbaa.core.configuration.task_config import outputTable, Taskconfig from cbaa.core.infrastructure.bigquery_client import (
get bigquery_client, serialize_bigquery_record,
）
from cbaa.core.infrastructure.error_handling import ValidationError from cbaa.core.pipeline.data_contract import Datacontract, Schistory from cbaa.core.pipeline.sql_building import string_literal from cbaa.core.pipeline.sql_building import table_id as sql_table_id
_IDENTIFIER = re.compile(ri^[A-Za-z_][A-Za-z0-9_]*$*)
_INPUT_PLACEHOLDER = re.compile(ri\fN{ input_(\w+)_table VV)
RUN_ID_PART = re.compile(r[^A-Za-z0-9_]")
class TableArtifact(TypedDict):
*An XCom-safe pointer to a materialized strategy dataset."""
table id: str row count: int
class BigQueryArtifactstore:
"""Materialize and publish strategy data without passing rows through XCom."""
definit (self) -> None:
elf._client = get_bigquery_client(
elf._project_id = self._client.projec
@property
def client(self) -> Any: return self. _client
def run_query
self, config: Taskconfig, stage_name: str, sql: str, run_id: str,
inputs: dict[str, TableArtifact] | None = None,

