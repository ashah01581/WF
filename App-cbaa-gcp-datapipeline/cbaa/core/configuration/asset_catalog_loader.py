*Load the shared logical asset catalog."". from typing import Any import yaml
from cbaa.core.configuration. config_paths import asset_catalog_path from cbaa. core. configuration. config value resolver import substitute_placeholders from cbaa.core infrastructure.error_handling import ValidationError
def load asset catalog(variables: dict[str, str]) › dict[str, dict[str, Any]]:
catalog_path = asset_catalog_path()
if not catalog_path.exists():
raise ValidationError(f Logical asset references require an asset catalog: {catalog_path])
with catalog path.open(encoding-"utf-8) as file:
raw catalog = yaml.safe_load(file) or f}
if not isinstance(raw_catalog, dict) or not isinstance(raw_catalog-get ("assets"), dict):
raise ValidationError(fAsset catalog must contain an 'assets' mapping: {catalog path])
grouped catalog = substitute placeholders (raw_catalog['assets"], variables)
catalog: dict[str, dict[str, Any]] = {}
for namespace, entries in grouped_catalog.items ():
if not isinstance(entries, dict):
raise ValidationError(fiAsset namespace {namespace!r} must map to an object)
for name, asset in entries.items(): if not isinstance(asset, dict):
raise ValidationError(f"Asset {namespace}{namels} must map to an object")
catalog[f" {namespace} • {name]"] = asset
return catalog
