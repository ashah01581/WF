"iDefine pipeline stages, dependencies, and validation.
Plans remain independent of Airflow, and domains register their own stage types.
from collections.abc import Iterable from dataclasses import dataclass, field from enum import StrEnum from typing import Any
from cbaa.core.configuration.task_config import Taskconfig
6
7
8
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
30Ø
313233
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
class StageType(StrEnum):
"List the generic stage types available to every pipeline.*..
START = "start" # box start
READINESS = "readiness®
# FLAG_CHK
NOTIFY DATA UNAVAILABLE = "notify_data_unavailable" # FLAG_CHK exit 7 email
SQL = sql
# PREP / SCENFLOW SQL
CONTRACT = "contract®
PUBLISH = "publish"
PENDING = "pending" # legacy step not translated yet
RECONCILE = "reconcile"
AUDIT = audit®
CLEANUP = "cleanup" # FINISH
@dataclass(frozen-True)
class Pipelinestage:
"Define a named stage, its dependencies, and its settings.i.
name: str
stage_type: str
depends_on: tuple[str, ...] = ()
settings: dict[str, Any] - field(default_factory-dict)
def
post init (self) -> None:
if not self,name:
raise ValueError("pipeline stage name cannot be empty")
if not self, stage type;
raise Valuerror(f"pipeline stage {self.namelr} needs a stage type")
object,_
_setattr_
object..
_(self,
_setattr_
"stage_type", str(self,stage_type))
(self, "settings", dict(self,settings))

