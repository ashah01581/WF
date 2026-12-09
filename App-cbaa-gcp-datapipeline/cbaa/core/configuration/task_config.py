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