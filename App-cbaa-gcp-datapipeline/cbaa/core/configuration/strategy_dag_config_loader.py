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


def _resolve_asset references(config: dict[str, Anyl, variables: dict[str, str]) -› dict[str, Any]:
"Expand logical asset references into resolved table mappings.""" references = section:
name: spec if section == "inputs" else spec.get ("asset") for name, spec in config.get (section, (}).items) if (
isinstance(spec, str)
if section == "inputs"
else isinstance(spec, dict) and "asset" in spec
for section in ("inputs", "outputs")
catalog = load asset_catalog(variables)
resolved = dict(config)
for section, section_refs in references.items():
if not section_refs:
continue
resolved_section = dict(config[section])
for name, asset_name in section_refs.items ():
if asset name not in catalog: raise ValidationError(
f{config['dag_id']} references unknown logical asset {asset_name!r}"
asset = catalog[asset_name]
if section == "inputs":
resolved_section[name] = {"*asset, "asset": asset_name}
else:
override = dict(resolved_section[name])
override, pop("asset", None)
resolved_section[name] = {**asset, override}
resolved[section] = resolved_section
return resolved
