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


@dataclass (frozen=True)
class Stagecontext:
"""provide shared values to a stage builder."..
config: Taskconfig contract: Any package: str
@dataclass(frozen=True)
class PipelinePlan:
*"An executable strategy plan for one input or an input group. strategy_id: str
stages: tuple[Pipelinestage, ...]
contract: Any | None = None
def validate_stage_types(self, known_stage_types: Iterable[str]) -> None:
""Reject stage types that have no registered shared builder.*.*
unknown = sorted({stage.stage_type for stage in self.stages} - set(known_stage_types))
if unknown:
raise ValueError(f"Pipeline {self.strategy_id!r} uses unknown stage types: {unknown})
def only_stage(self, stage_type: str) -> Pipelinestage:
**Return the one stage of * stage_type"
required by the compiler.®"*
matches = [stage for stage in self.stages if stage.stage_type = stage_type]
if len(matches) I= 1: raise ValueError(
F*pipeline {self.strategy_idIr} requires exactly one {str(stage_type) Ir} stage, " fifound {len (matches)}i
return matches [0]



def ordered stages(self) -> tuple[Pipelinestage, ...]:
stages = {stage.name: stage for stage in self.stages}
if len(stages) I= len(self.stages):
raise Valueerror(f"Pipeline {self.strategy_id|r} contains duplicate stage names") for stage in self.stages:
missing = set(stage.depends_on) - stages.keys()
if missing:
raise ValueError(
f"Stage {stage.namelr] depends on missing stages: {sorted(missing)]
ordered: list[PipelineStage] = []
completed: set[str] = set)
pending = dict(stages)
while pending:
ready = l
stage
for stage in pending.values()
if all (dependency in completed for dependency in stage.depends_on)
if not ready:
raise ValueError(f"pipeline {self.strategy_idlr} contains a dependency cycle)
ordered. extend (ready) for stage in ready:
del pending[stage. name] completed. add(stage.name)
return tuple(ordered)



