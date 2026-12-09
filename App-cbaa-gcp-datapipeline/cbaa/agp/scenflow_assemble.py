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


