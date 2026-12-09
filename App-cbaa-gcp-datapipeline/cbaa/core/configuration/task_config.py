''"Build the typed configuration passed to each strategy task. "''' import re
from collections.abc import Mapping from dataclasses import dataclass, field from typing import Any
from cbaa.core. infrastructure.error_handling import Validationerror
_PROJECT = rI[a-z][a-z0-9-]*"
ENAME=P”［A-2日-2_］［4-2日-20-9_］*※
_IDENTIFIER = re.compile(rf"^{_NAME}$*)
_QUALIFIED_NAME = re.compile(rf"^(P: {_PROJECT}\.)?{_NAME}\.{_NAME]$")
@dataclass(frozen=True)
class OutputTable:
"ạiA table the strategy writes;
merge mode" applies to WRITE APPEND publication."'
dataset: str table: str
merge_mode: str = "upsert"
write_disposition: str = "WRITE_APPEND"
@property
def table_ref(self) -› str:
return f"{self .dataset}. {self.table}
@dataclass(frozen-True) class ReadinessSettings:
"Legacy FLAG CHK: the inputs (catalog assets) checked in the source load ledger. "m
sources: tuple[str, ...] = ()
poke_interval_seconds: int = 900
timeout_seconds: int = 21600
@dataclass (frozen-True)
class Cbspsettings:
profile key; str = "CBSP_PROFILE_SECRET_ID"
max cons alerts_per request: int - 10000
mode; str | None = None
@dataclass(frozen-True)
class Taskconfig:
store resolved names and settings for one strategy DAG.
"tables* contains Bigguery names and assets* contains source ledger names.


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
dag id: str
outputs: Mapping[str, outputTable] = field(default_factory=dict)
tables: Mapping[str, str] = field(default_factory=dict)
assets: Mapping[str, str] = field(default_factory=dict)
functions: Mapping[str, str] = field(default_factory=dict)
artifact_dataset: str | None = None
artifact_ttl hours: int = 24
readiness: ReadinessSettings = ReadinessSettings)
cbsp: Cbspsettings = Cbspsettings)
failure_events: tuple[str, ...] = ("dag_failure",)
64
65
66
67
68
69
@property def artifacts
dataset(self) -> str:
"Dataset for run-scoped artifacts (DAG config "*artifacts.dataset**)."** if not self.artifact_dataset:
raise ValidationError(f"{self.dag id] has no configured artifacts.dataset)
return self.artifact dataset
70
71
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
on_demo C
def output(self, name:
str -> OutputTable:
if name not in self.outputs:
raise ValidationError(f {self.dag_id} has no configured output {namelr])
return self.outputs[name]
def build_task_config(dag_config: dict[str, Any]) -> Taskonfig:
"*Resolve and validate every name a strategy task uses.*I.
dag_id = dag_config[dag_id"]
if "landing" in dag_config: raise ValidationError(
f"{dag_id} DAG config has a landing section, but strategies never land sources. "
"Declare the source as a catalog input; its source landing DAG records each load " in the source load ledger.
outputs name:
inputs = dag_config.get('inputs", {})
_output (name, spec) for name, spec in dag_config.get"outputs f})items()}
tables = {name: _input_table(name, spec) for name, spec in inputs.items()s
assets = {name: spec["asset"] for name, spec in inputs.items() if spec.get("asset®)}
artifacts = dag_config.get ("artifacts", f})
if not artifacts,get ("dataset"):
raise ValidationError(f"{dag_id} has no configured artifacts.dataset")
ttl hours = artifacts, get ("ttl hours", 24)
if not isinstance(ttl hours, int) or ttl hours ‹ 1: return Taskconfigl
raise Validationerror("artifacts,ttl_hours must be a positive integen")


return Taskconfig( dag_id-dag_ id,
8
outputs-outputs, tables-tables, assets-assets,
functions={
name: _qualified(ffunction {name}i, value)
for name, value in dag config.get ("functions", (}) items () artifact dataset=_ identifier(artifacts["dataset"l, "artifact dataset"), artifact ttl_hours-ttl_hours,
readiness= readiness(dag_config.get ("readiness", {}), tables, assets), cbsp=Cbspsettings(**dag_config.get ("cbsp", {})),
failure_events=tuple(
dag config.get ("notifications", (}).get ("on failure", I"dag failure"1)
def
_output(name: str, spec: dict[str, Any]) > outputTable: return OutputTable(
dataset-_identifier(spec["dataset"], f"output {name} dataset"), table-_identifier(spec["table"], f"output {name} table"), merge_mode=spec.get ("merge_mode", "upsert"), write_disposition=spec.get ("write_disposition", "WRITE APPEND"),
def readiness
spec: dict[str, Any], tables: dict[str, str], assets: dict[str, str]
-› ReadinessSettings:
sources = spec.get ("sources", I])
if not isinstance(sources, list):
raise ValidationError("readiness,sources must be a list of input names")
for name in sources:
if name not in tables:
raise ValidationError(f"Readiness source {name!r} is not a configured input")
if name not in assets:
raise ValidationError(f"Readiness source {name!r} is not a catalog asset")
if len(set (sources)) 1= len(sources):
raise ValidationError("readiness, sources lists an input more than once")
defaults = ReadinessSettings()
return ReadinessSettings sources-tuple (sources),
poke _interval_seconds=spec,get ("poke_interval_seconds", defaults,poke_interval_seconds), timeout_seconds=spec, get ("timeout_seconds", defaults,timeout_seconds),


def _input table(name: str, spec: dict[str, Any]) -> str:
parts = [spec.get ("project"), spec.get ("dataset"), spec.get ("table")]
_qualified(f"input {name}", ".".join(part for part in parts if part))
def _identifier(value: str, label: str) -> str: if not isinstance(value, str) or not .
_IDENTIFIER.fullmatch(value):
raise ValidationError(f"Invalid BigQuery name for {label}: {value!r}")
return value
59
60
def
_qualified(label: str, value: str) > str: if not isinstance(value, str) or not _QUALIFIED_NAME.fullmatch(value):
raise ValidationError(fInvalid BigQuery name for {label}: {value!r}")
return value
