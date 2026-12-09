*"Load and validate strategy DAG configuration."*'"
import json
from importlib import resources from typing import Any
import jsonschema import yaml
from cbaa. core.configuration.asset_catalog_loader import load asset_catalog from cbaa.core. configuration. config_paths import strategy_dag_config path from cbaa.core.configuration. config_value_resolver import substitute_placeholders from cbaa.core.configuration.environment_manifest import environment_values from cbaa. core.infrastructure.error_handling import ValidationError
def load strategy_dag_config(config_filename: str) -> dictstr, Any]:
"Load, resolve, and validate a strategy DAG configuration."'"
config path = strategy_dag_config_path (config filename)
with config_path.open(encoding-"utf-8") as file:
config = yaml. safe_load(file) or f}
if not isinstance(config, dict):
raise ValidationError(f®Strategy DAG configuration must be a mapping: {config path])
variables = environment_values)
config = substitute placeholders(config, variables)
schema_text = (
resources. files('cbaa. core. configuration")
•joinpath("strategy_dag_config_schema. json")
•read_text (encoding-"utf-8*)
schema = json. loads(schema_text)
jsonschema.validate(instance=config, schema=schema) return resolve_asset_references (config, variables)

