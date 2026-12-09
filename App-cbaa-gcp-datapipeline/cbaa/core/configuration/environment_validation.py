''"'"Validate required runtime environment values."*"
environment_validation.py
import os import re
from cbaa. core. infrastructure.error handling import ValidationError
_DATASET = re. compile(r"^[A-Za-z_][A-Za-20-9_1*$")
def require env_values(*names: str) -> tuple[str, ...]:
""Return required environment variable values in argument order."*«
values = [os.getenv(name) for name in names]
missing = [name for name, value in zip(names, values) if not value]
if missing:
raise ValidationError(f*[', 'join (missing)} must be configured")
return tuple(value for value in values if value is not None)
def require dataset_env(name: str) -> str:
""Return a required environment dataset value after validating its name."==
(value,) = require_env_values(name)
if not _DATASET.fullmatch(value):
raise ValidationError(f" (name) is not a valid dataset name®)
return value
