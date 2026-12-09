1
2
baa-gop-datapipeline > baa > agp > pipeline.py
"'"Compose shared AGP (SCENFLOW) stages without importing Airf1ow."'"
4
5
from typing import Any
from cbaa.core.pipeline.pipeline_definition import Pipelinestage
ASSEMBLE_STAGE = "scenflow_assemble"
ALERT_ASSEMBLY = "alert_assembly"
AGP_STAGE_TYPES = frozenset((ALERT_ASSEMBLY})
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
def assemble_stage(after: str, cbaa_strategy_id: int, scenflow_contract: Any) -> PipelineStage:
"""Build the stage that turns SCENFLOW findings into alerts.""" return PipelineStage(
ASSEMBLE_STAGE, ALERT_ASSEMBLY, (after,),
"scenflow_from": after, cbaa strategy_idi: cbaa_strategy_id,
"contract": scenflow_contract,
-