1
2
*"Turn SCENFLOW findings into canonical alerts (legacy SCENFLOW, alert generation).
This replaces the alert-generation tail of legacy "'agp_00_exe_scenario_rule.sas"'.
4
5
6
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
32
import logging
from collections.abc import Mapping from typing import Any
from
rom cbaa.core.configuration.task_config import TaskConfig from
cbaa.core.infrastructure.artifact_staging import TableArtifact
From
cbaa.core.infrastructure.error_handling import ValidationError
from
cbaa.core.pipeline.data_contract import DataContract
from cbaa.core.pipeline.sql_building import identifier, int_list, string literal, uuid from from cbaa.postagp.alert_model import
ACTIONABLE_ENTITY_COLUMN, ALERT_CONTRACT, PLATFORM_COLUMNS, SCENFLOW_REQUIRED_COLUMNS,
AlertStatus,
from cbaa.postagp.engine_run import EngineRun, require_columns
logger = logging.getlogger(.
_name_
REQUIRED_TYPES = 1
"scenario_id"; "INT64",
"contributing_object_id"; "STRING",
"date_of_occurence"; "DATE",

33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
def check_scenflow output(columns: Mapping[str, str], contract: Datacontract | None = None) •› Nones
Validate the columns SCENFLOW returns (its findings)."" require_columns (columns, SCENFLOW REQUIRED_COLUMNS, "SCENFLOW findings") for name, kind in _REQUIRED_TYPES.items):
if columns [name] |= kind:
raise ValidationError(f"SCENFLOW findings column {name] must be (kind]")
if columns.get (ACTIONABLE ENTITY COLUMN, "STRING) I= "STRING";
raise ValidationError(f"SCENFLOW findings column {ACTIONABLE_ENTITY_COLUMN] must be STRING)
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
）→> str：
"Build SOL that converts findings to canonical alerts...
actionable = (
"COALESCE((ACTIONABLE_ENTITY COLUMN}, contributing_object_id)
if ACTIONABLE_ENTITY COLUMN in columns else "contributing object_id
group_case = "join(
*"WHEN {scenario} THEN {string literal(group)} for scenario, group in sorted(groups.items())
business_date = "CAST (@business_date AS STRING)"
strategy = "CAST(@strategy_id AS STRING)"
passthrough = I
identifier (name) for name in columns
if name not in (*SCENFLOW_REQUIRED_COLUMNS, ACTIONABLE_ENTITY_COLUNN)
alert_key = (
f"CONCAT ({strategy}, 'I', CAST(scenario_id AS STRING), "I', contributing object id, " frI', {business_date})*





