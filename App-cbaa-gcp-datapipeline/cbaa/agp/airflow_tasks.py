"""Build Airflow tasks for the shared AGP (SCENFLOW) stages."""

from collections.abc import Callable
from typing import Any

from airflow.decorators import task

from cbaa.agp.pipeline import AGP_STAGE_TYPES, ALERT_ASSEMBLY
from cbaa.agp.scenflow_assemble import assemble_alerts_task
from cbaa.core.pipeline.pipeline_definition import PipelineStage, StageContext

StageBuilder = Callable[[PipelineStage, dict[str, Anyl, StageContext], Any]

def assemble_alerts_stage(
    stage: PipelineStage, inputs: dict[str, Any], context: StageContext
) -> Any:

    return task(task_id=stage.name) (assemble_alerts_task)( 
        scenflow=inputs [stage.settings["scenflow_from"]l,
        config=context.config,
        stage_name=stage.name,
        cbaa_strategy_id=stage.settings["cbaa_strategy_id"],
        contract=stage.settings.get ("contract"),
    )


STAGE_BUILDERS: dict[str, StageBuilder] = {
    ALERT_ASSEMBLY: assemble_alerts_stage,
}
if STAGE_BUILDERS.keys() != AGP_STAGE_TYPES:
    raise RuntimeError("Every AGP stage type needs exactly one stage builder")
