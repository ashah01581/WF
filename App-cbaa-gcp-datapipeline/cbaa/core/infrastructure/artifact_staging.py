    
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



def delete_run_artifacts(self, config: Taskconfig, run_id: str) -> None:
"""Delete the run's transient artifacts.Expiration remains a recovery guard if cleanup does not run.""«
prefix = fa strategy_[identifier(config,dag id, 'dag id'))."
suffix = f_ {self._run part(run id)}"
dataset_ref = f"{self. project_id}{config,artifacts_dataset]"
for table in self. client. list tables(dataset ref):
table_name = table. table_id
if table_name.startswith(prefix) and table_name.endswith(suffix):
self._client.delete_table(f"{dataset_ref}.{table_name]", not_found_ok=True)
def _artifact_table_id(self, config: Taskconfig, stage_name: str, run_id: str) → str:
dag_id = identifier(config.dag id, dag ide)
stage =
stunidentifier (stage_name, stage name*)
f" {self._project_id] {config.artifacts_dataset}."
"_strategy {dag id) (stage)_{self._run part(run_id))
def _artifact(self, table_id: str) -› TableArtifact:
return "table_id": table_id, "row count": self._client.get_table(table_id) .num_rows}
def _create_artifact_table(
self,
table id: str, query: str, config: TaskConfig,
query_parameters: list[Any] | None = None,
) → None:
ttl_hours = config.artifact_ttl_hours
if query_parameters:
# DDL rejects query parameters, so write directly
job_config = bigquery.QueryJobConfig(
destination-table_id, write_disposition="WRITE_TRUNCATE", create disposition="CREATE_IF NEEDED", query_parameters-query_parameters,
self._client.query (query, job_config-job_config) .result()
table = self. _client.get_table(table_id)
table,expires = datetime.now(UTC) * timedelta(hours ttl_hours)
self._client.update_table(table, ["expires"])
return
statement = (
F"CREATE OR REPLACE TABLE " {table_id}® "
"ОДЕНУ. (С, Лог) но) «ТЕЛЕВТАР, ДО(СИТ „ТИВТАР(),
f"AS {query)"
self._client.query(statement), result()

def
_columns(self, table id: str) > list[str]:
columns = [
_identifier (field.name, "source column") for field in self _client.get_table(table_id).schema
if not columns:
raise ValidationError(fArtifact (table_id) has no columns to publish")
return columns
@staticmethod
def _contract_keys(contract: Datacontract, columns: list[str]) -> list[str]:
if not contract.business_keys:
raise ValidationError(
"Contract {contract.name} must define business_keys for idempotent publication"
keys = [identifier(key, "business key") for key in contract.business_keys]
missing keys = set (keys) - set(columns)
if missing keys:
raise ValidationError(
"Contract {contract.name} business_keys missing from artifact: "
*"{sorted (missing_keys)}
return keys
@staticmethod
def _key_join(keys: list[str]) -› str:
return AND ".join(f™target. {key} = source."{key)*" for key in keys)
@staticmethod
def _replace_statement(target_table: str, source_table: str, columns: list[str]) -> str:
column list =", "join(f** {column]*" for column in columns) return
*"CREATE TABLE IF NOT EXISTS "{target table}" AS SELECT * FROM " p"" {source_table}" WHERE FALSE; "
*BEGIN TRANSACTION; "
*DELETE FROM " {target table]" WHERE TRUE; " f"INSERT INTO "{target table}" ({column_list}) "
¡"SELECT {column_list} FROM " {source_table}"; "
"COMMIT TRANSACTION;*


def.
_merge_statement self, target_table: str, source_table: str, columns: list [str], keys: list[str],
update_matched: bool = True,
→>Str：
update columns = [column for column in columns if column not in keys]
column list = "
"join(f"* {column]*" for column in columns)
value_list = ", " join(f"source." {column}*" for column in columns)
update_clause =
if update_columns and update_matched:
assignments = "
', " join(f"* {column} = source. {column}*" for column in update_columns)
update_clause = f"WHEN MATCHED THEN UPDATE SET {assignments} "
return
"CREATE TABLE IF NOT EXISTS {target_table}" AS SELECT * FROM " p"{source_table} WHERE FALSE;
+'MERGE
{target_table} AS target USING {source_table} AS source "
f"ON {self. key_join(keys)}
f" {update_clause]WHEN NOT MATCHED THEN INSERT ({column list}) VALUES ({value list))


def _history publication(
self, target_table:
str,
source_table:
str,
columns: list[str], output: OutputTable, contract: DataContract,
) > tuple[str, str]:
history = contract.history
if history is None:
raise ValidationError(fiContract {contract.name} has no history settings)
if output write_disposition = "WRITE_TRUNCATE":
raise ValidationError
"Contract {contract.name} keeps history, so its output cannot use WRITE TRUNCATE
keys = self._contract_keys(contract, columns)
missing = sorted(set(history.columns) - set(columns))
if missing:
raise ValidationError(
"Contract {contract.name} history columns missing from artifact: {missing]"
self._reject unusable_history_keys(source_table, keys, contract)
statement = self._scdz_statement(target_table, source_table, columns, keys, history)
count_query
"SELECT COUNT(*) AS row_count FROM "{source_table}" AS source "
"JOIN {target_table} AS target ON {self._key_join(keys)}. fAND {self. _open_row(history)}
return statement, count_query


331
332
333
334
335
336
337
338
339
340
341
342
343
344
345
346
347
348
349
350
351
352
353
354
355
356
357
358
359
360
361
362
363
364
365
366
367
368
369
370
371
372
def_reject_unusable history_keys(
self, source_table: str, keys: list[str], contract: Datacontract
-> None:
"Each incoming key must retire at most one open row and become one open row.""w
key_list = "
".join(f"'(key)" for key in keys)
any null = " OR "
„join(f{key)" IS NULL" for key in keys)
result = next
iter(
self._client.query(
*SELECT (SELECT COUNT (*) FROM " f* (SELECT {key_list} FROM " {source_table} "
f*GROUP BY {key_list} HAVING COUNT(*) > 1)) AS duplicate_key_count, " f" (SELECT COUNTIF (fany_null}) FROM "{source_table}*) AS null_key_count"
).result ()
f result["duplicate_key_count"] or result["null_key_count"]:
raise ValidationError(
"Contract {contract.name} history publication needs one row per non-null "
"business key; found {result['duplicate_key_count']} duplicate and " f"{result[ 'null_key_count"]} null keys®
@staticmethod
def _open_row(history: ScHistory) -> str:
end_date =
_identifier (history.end date, history column")
return (
f* (target."{end_date}" = DATE {string literal (history.open_end_date)} "
f"OR target."(end date}" IS NULL)"


363
364
365
366
367
368
369
370
371
372
373
374
375
376
377
378
379
380
381
382
383
384
385
386
387
388
389
390
391
392
393
394
395
396
397
398
399
400
401
402
403
404
405
406
407
408
409
410
def
_scd2_statement(
self, target_table: str, source_table: str, columns: list[str], keys: list[str], history: Schistory,
> str:
mone MERGE: retire the open row of each incoming key, then insert the incoming row.
The source is read twice: the scd retire" copy matches open target rows and closes them; the other copy never matches and is inserted as the new open row.
www
current_flag =
identifier (history.current flag, "history column")
end_date = _identifier(history.end_date, "history column")
column list = ",
overrides = {
"join(f"* {column]*" for column in columns)
current_flag: string_literal (history.current_value), end date: fDATE {string_literal (history.open_end_date)]",
value_list =", ".join(overrides.get(column, f"source."{column}*") for column in columns) return (
"CREATE TABLE IF NOT EXISTS '{target_table} AS SELECT * FROM " f"* (source_table}" WHERE FALSE; " f*MERGE {target_table)" AS target USING (* f"SELECT TRUE AS _scd_retire, * FROM '{source_table]" "
F"UNION ALL SELECT FALSE AS _scd_retire, * FROM " {source_table}") AS source " fON source._scd_retire AND {self._key_join(keys)} AND {self._open_row(history)} "
"WHEN MATCHED THEN UPDATE SET "
*** {current flag) = {string_literal(history.retired value)}, "
p** {end_date}^
= CURRENT_DATE({string_literal (history.timezone)}) "
"WHEN NOT MATCHED AND NOT source._scd_retire THEN "
*"INSERT ({column_list}) VALUES ({value_list})
@staticmethod
def _run_part(run_id: str) -> str:
return _RUN_ID_PART.sub("_", run_id)[-48:]
def
identifier(value: str, label: str) -> str: if not IDENTIFIER.fullmatch(value):
raise ValidationError(fInvalid {label}: {valuelr?")
return value
def
_table(artifact: TableArtifact) -› str:
return sql_table_id(artifact["table_id"], "artifact table")

