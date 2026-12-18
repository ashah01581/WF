"""Turn SCENFLOW findings into canonical alerts (legacy SCENFLOW, alert generation).

This replaces the alert-generation tail of legacy "'agp_00_exe_scenario_rule.sas"'.
"""

import logging
from collections.abc import Mapping 
from typing import Any

from cbaa.core.configuration.task_config import TaskConfig 
from cbaa.core.infrastructure.artifact_staging import TableArtifact
from cbaa.core.infrastructure.error_handling import ValidationError
from cbaa.core.pipeline.data_contract import DataContract
from cbaa.core.pipeline.sql_building import identifier, int_list, string_literal, uuid_from 
from cbaa.postagp.alert_model import (
    ACTIONABLE_ENTITY_COLUMN, 
    ALERT_CONTRACT, 
    PLATFORM_COLUMNS, 
    SCENFLOW_REQUIRED_COLUMNS,
    AlertStatus,
)
from cbaa.postagp.engine_run import EngineRun, require_columns

logger = logging.getlogger(__name__)

_REQUIRED_TYPES = {
    "scenario_id": "INT64",
    "contributing_object_id": "STRING",
    "date_of_occurence": "DATE",
}


def check_scenflow_output(columns: Mapping[str, str], contract: Datacontract | None = None) -› None:
    """Validate the columns SCENFLOW returns (its findings)."""
    require_columns (columns, SCENFLOW_REQUIRED_COLUMNS, "SCENFLOW findings") 
    for name, kind in _REQUIRED_TYPES.items():
        if columns [name] != kind:
            raise ValidationError(f"SCENFLOW findings column {name} must be {kind}")
    if columns.get(ACTIONABLE_ENTITY_COLUMN, "STRING") != "STRING":
        raise ValidationError(f"SCENFLOW findings column {ACTIONABLE_ENTITY_COLUMN} must be STRING")
    reserved = sorted(set(columns) & set(PLATFORM_COLUMNS))
    if reserved:
        raise ValidationError(f"SCENFLOW Findings may not return platform columns {reserved}")
    if contract is not None and contract.fields:
        expected = {name.lower(): kind for name, kind in contract.fields}
        require_columns(columns, list(expected), faSCENFLOW findings ({contract.name})")
        wrong = sorted(name for name, kind in expected.items() if columns[name] I= kind)
        if wrong:
            raise ValidationError(f"SCENFLOW findings have wrong types for {wrong]")


def build assembly_sql(
    columns: Mapping[str, str], scenario_ids: list[int], groups: Mapping[int, str]
) -> str:
    """Build SOL that converts findings to canonical alerts."""
    actionable = (
    f"COALESCE({ACTIONABLE_ENTITY COLUMN}, contributing_object_id)"
    if ACTIONABLE_ENTITY COLUMN in columns 
    else "contributing_object_id"
    )
    group_case = "".join(
        f"WHEN {scenario} THEN {string literal(group)}" 
        for scenario, group in sorted(groups.items())
    )
    business_date = "CAST (@business_date AS STRING)"
    strategy = "CAST(@strategy_id AS STRING)"
    passthrough = [
        identifier (name) 
        for name in columns
        if name not in (*SCENFLOW_REQUIRED_COLUMNS, ACTIONABLE_ENTITY_COLUNN)
    ]
    alert_key = (
        f"CONCAT ({strategy}, '|', CAST(scenario_id AS STRING), '|', contributing_object_id, " 
        f"'|', {business_date})"
    )

alert key =
f" CONCAT ({strategy), 'I', CAST(scenario id AS STRING), 'I', contributing object id, f"'|', {business_date})
group_key = (
f" CONCAT ({strategy], "I', cons_group, "|', actionable_entity_id, 'I', {business_date})"
select_list = ", In "join(
fi (uuid from(alert key)} AS alert id", f" (uuid from(group_key)} AS alert_grp_id,
"@strategy_id AS strategy_id,
"cons_group",
"scenario_id",
"contributing object id", actionable entity idi,
"date_of_occurence",
"@business_date AS business date",
"@run id AS run idi
"@metadata_version AS metadata_version", f* {(Alertstatus,NEW.value]' AS status",
"CAST(NULL AS STRING) AS status_reason",
"CAST(NULL AS STRING) AS qa details",
"CAST (NULL AS STRING) AS kels_details",
"'N' AS aged alert indicator",
*passthrough,
group_expression = (
f"CASE scenario id {group_case} END" if group_case else "CAST(NULL AS STRING)"
star = f"* EXCEPT ({ACTIONABLE_ENTITY_COLUMN])" if ACTIONABLE_ENTITY_COLUMN in columns else "*"
return (
"WITH keyed AS (\n"
f" SELECT {star}, {group_expression} AS cons_group, \n" {actionable} AS actionable_entity_id\nại
FROM [{ input_scenflow_table }}\ni
f WHERE scenario id IN {int_list (scenario_ids)}\n"
)\n"
fSELECT\n {select_list}\nFROM keyed



def assemble alerts task( scenflow: TableArtifact, config: Taskconfig, stage_name: str,
cbaa strategy id: int,
contract: DataContract | None = None,
**context: Any,
) -> TableArtifact:
run = EngineRun(config, stage_
name, cbaa_strategy_id, context)
columns = run.columns(scenflow)
check_scenflow output(columns, contract)
metadata = run.load_metadata()
scenarios = metadata.effective_scenarios(
sql = build assembly_sql(columns, sorted(scenarios), metadata.consolidation_groups())
alerts = run.materialize(sql, {scenflow: scenflow})
dropped = scenflow["row_count"] - alerts["row_count"]
if dropped:
Logger .info
*%s dropped %s findings of scenarios not effective on %s, stage_name, dropped, run. business_date,
return run.store, validate_contract (alerts, ALERT_CONTRACT)


