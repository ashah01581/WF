"""Compose shared AGP (SCENFLOW) stages without importing Airf1ow."""

from typing import Any

from cbaa.core.pipeline.pipeline_definition import Pipelinestage

ASSEMBLE_STAGE = "scenflow_assemble"
ALERT_ASSEMBLY = "alert_assembly"
AGP_STAGE_TYPES = frozenset((ALERT_ASSEMBLY})


def assemble_stage(after: str, cbaa_strategy_id: int, scenflow_contract: Any) -> PipelineStage:
    """Build the stage that turns SCENFLOW findings into alerts.""" 
    return PipelineStage(
        ASSEMBLE_STAGE, 
        ALERT_ASSEMBLY, 
        (after,),
        {
            "scenflow_from": after, 
            "cbaa_strategy_id": cbaa_strategy_id,
            "contract": scenflow_contract,
        },
    )
