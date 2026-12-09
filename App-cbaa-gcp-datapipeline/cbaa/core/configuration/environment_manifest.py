'*"Read the Composer-selected environment manifest.***
import os
from pathlib import Path
import yaml
from cbaa.core. configuration.config_paths import environment_config_dir from cbaa.core.infrastructure.error_handling import ValidationError
COMPOSER_ENV_VAR =
COMPOSER_ENVI
def manifest path() -> Path:
environment = os.environ.get (COMPOSER_ENV_VAR)
if not environment:
raise ValidationError(f" {COMPOSER_ENV_VAR} must be set®)
if environment not in SUPPORTED_COMPOSER_ENVS:
supported = , " join(sorted (SUPPORTED_COMPOSER_ENVS))
raise ValidationError(f* {COMPOSER ENV_VAR] must be one of: {supported}")
return environment_config_dir() / f{environment}.yaml
def environment_values)
-> dict[str, str]:
path = manifest_path()
if not path.exists():
raise ValidationError(f"Environment manifest not found: {path]*)
with path.open(encoding-"utf-8") as file:
raw = yaml.safe_load(file) or {}
if not isinstance(raw, dict):
raise ValidationError(fEnvironment manifest must be a mapping: {path]")
return {str(key): str(value) for key, value in raw.items() if value not in (None,