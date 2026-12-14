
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

query_parameters: list[Any] | None = None,
) -> TableArtifact:
""Materialize sql as this stage's artifact.
**({ input_‹name>_table }}" reads the artifact passed as **inputs[name]""; every input must be read and every placeholder must have an input.
inputs = inputs or (}
referenced = set(_INPUT_PLACEHOLDER.findall (sq1))
if referenced I= set(inputs): raise ValidationError(
f"Stage {stage_name} SQL reads inputs {sorted (referenced)} f"but was given {sorted (inputs)}"
rendered = _INPUT_PLACEHOLDER.sub(lambda match: f"" {_table(inputs[match.group(1)])}*", sql)
table_id = self._artifact_table_id(config, stage_name, run_id)
self. create_artifact_table(table_id, rendered, config, query_parameters)
return self._artifact(table_id)
def create_table_if_missing(self, output: OutputTable, template: TableArtifact) -> str:
"""Create an empty output shaped like an artifact so history reads succeed."""
table_id = sql_table_id(f" {self. _project_id}. {output.table_ref}", "output table")
self._client.query(
*"CREATE TABLE IF NOT EXISTS {table_id}" AS "
*"SELECT * FROM "{table(template)}" WHERE FALSE* )-result()
return table_id
def validate contract(self, artifact: TableArtifact, contract: Datacontract) -› TableArtifact:
checked_fields = tuple(dict.fromkeys((*contract.required_fields, *contract.business_keys)))
if not checked fields: return artifact
null_checks = ", ",join(
F"COUNTIF(" (_identifier(field, 'contract field")}" IS NULL) AS "{field)_null_count*" for field in checked fields
result = next(
self._client. query(f*SELECT {null_checks} FROM "{_table(artifact)}"").result()
failures = [field for field in checked_fields if result[f"{field}_null_count®]] if failures:
raise ValidationError(
*"Data contract failed for {contract,name}; null values in {failures}" if contract, business_keys;
keys = ", ",join(
f" (_identifier (key, 'business key')}*" for key in contract,business_keys

)

duplicate_result = next
self._client.query(
"SELECT COUNT(*) AS duplicate key_count FROM " f" (SELECT {keys} FROM [table(artifact)} "
"GROUP BY (keys HAVING COUNT(* > 1)I
) result(
if duplicate_result[ duplicate key_count]:
raise ValidationError(
f"Data contract failed for {contract.name}; duplicate business keys"
return artifact
def read_records(self, artifact: TableArtifact) -> list[dict[str, Any]]:
"*"Read an artifact for a bounded external-service stage such as CBSP."*"
rows = self._client.query(f"SELECT * FROM L_table(artifact))*").result()
return [serialize_bigquery_record(dict(row)) for row in rows] def column_types(self, artifact: TableArtifact) -› dict[str, str]:
""Lower-case column name > standard SQL type of an artifact, in column order.""" return f
field.name.lower): _STANDARD TYPES.get (field.field type, field.field type) for field in self._client.get table(artifact["table_id"]) .schema
def replace_records
self, artifact: TableArtifact, records: list[dict[str, Any]]
) > TableArtifact:
"Replace an artifact after a bounded external-service enrichment stage."'. if not records:
return artifact
job_config = bigquery.LoadJobConfig(
write_disposition-"WRITE_TRUNCATE®, create disposition-"CREATE NEVER®,
source_format-bigquery, SourceFormat.NEWLINE_DELIMITED_JSON, autodetect-True,
schema_update_options=[bigquery, Schemaupdateoption.ALLOW_FIELD_ADDITION],
self._client.load_table_from_json(
records, artifact[table_id], job_config-job_config
) result()
return self. _artifact(artifact ["table_id'])

def publish(
self, artifact: Tablertifact, output: Outputtable, contract: Datacontract
> TableArtifact:
""write the artifact into output and return the verified target row count.
The target is never replaced, so its partitioning, clustering, policy tags, row access policies, and encryption survive. WRITE_TRUNCATE swaps the rows in one transaction; otherwise rows are MERGEd by the contract's business keys. A contract with history keeps SCD type 2 history instead (see _scd2_statement*).
row count is read back from the target (target rows for WRITE_TRUNCATE, artifact keys present in the target for MERGE), so reconciliation compares real outcomes.
target_table = sql_table_id(f" {self._project_id].{output.table_ref]", "output table")
source_table = _table(artifact)
columns = self._columns(source_table)
if contract.history:
statement, count_query = self. _history_publication(
target table, source_table, columns, output, contract
elif output.write_disposition = "WRITE_TRUNCATE":
statement = self._replace_statement(target_table, source_table, columns)
count query = f"SELECT COUNT(*) AS row count FROM "{target_table}*"
else:
keys = self._contract_keys(contract, columns)
statement = self._merge_statement(
target_table, source_table, columns, keys,
update_matched=output.merge_mode I= "insert_only",
count_query = (
f"SELECT COUNT(*) AS row count FROM {source_table]" AS source " f"JOIN {target_table) AS target ON {self._key_join(keys)}®
self._client.query(statement).result()
verified = next(iter(self._client,query(count_query),result()))["row_count"]
return ("table_id": target_table, "row_count": int (verified)}
def delete(self, artifact: TableArtifact) › None:
self._client.delete_table(artifact ["table_id"], not_found_ok=True)



