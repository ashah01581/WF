Explorer
- strategy_5012_config.yaml X
validation.py •
airflow tsks.py X
@ config_paths.py x
• Repos
App-cbaa-gcp-datapipeline > cbaa > agp > @ airflow_tasks.py
1
""Build Airflow tasks for the shared AGP (SCENFLOW) stages."'"
> App-cbaa-Compute_Stack
2
v App-cbaa-gcp-datapipeline
from collections.abc import Callable
› github
from typing import Any
v cbaa

v agp
from airflow.decorators import task
_init_py

@ airflow tasks.py
8
from
9
cbaa.agp.pipeline import AGP_STAGE_TYPES, ALERT_ASSEMBLY
From
cbaa.agp.scenflow_assemble import assemble_alerts_task
@ pipeline.py
10
* scenflow_assemble.py
11
from cbaa.core.pipeline.pipeline_definition import PipelineStage, StageContext
> connections

> core
12
13
StageBuilder = Callable[[PipelineStage, dict[str, Anyl, StageContext], Any]
> I|m
14
› metadata
15
def assemble_alerts_stage(
› orchestration
16
stage: PipelineStage, inputs: dict[str, Any], context: StageContext
> postagp
17
-> Any：
> preagp
18
19
return task(task_id=stage.name) (assemble_alerts_task)( scenflow=inputs [stage.settings["scenflow_from"]l,
_init_-py
20
config=context.config,
@ sdk.py
21
stage_name=stage.name,
> dags
22
cbaa_strategy_id=stage.settings["cbaa_strategy_id"],
> deploy
23
contract=stage.settings.get ("contract"),
> strategies
24

25
> tests
26
= airflowignore
27
STAGE_BUILDERS: dict[str, StageBuilder] = {
• gitignore
28
ALERT_ASSEMBLY: assemble_alerts_stage,
@ pyproject.toml
29
I README.md
30
if STAGE_BUILDERS,keys) 1= AGP_STAGE_TYPES:
= requirements-dev.txt
31
raise RuntimeError("Every AGP stage type needs exactly one stage builden")
= requirements.txt
32
• 5012.zip
I