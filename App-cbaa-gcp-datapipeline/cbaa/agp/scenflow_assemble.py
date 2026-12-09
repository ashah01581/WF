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


72
73
74
75
76
77
78
79
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104
105
106
107
108
109
110
111
112
113
114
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



4
5
6
7
8
9
1
2
4
5
6
7
8
9
1
2
~
38
39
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


