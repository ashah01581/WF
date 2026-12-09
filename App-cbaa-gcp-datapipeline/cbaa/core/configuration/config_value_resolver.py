Resolve placeholders in configuration values. **. import os import re
from typing import Any from cbaa.core. infrastructure.error_handling import ValidationError
_EN_VAR PATTERN = re. compile(r"\$\{(\w+)\}")
def substitute_placeholders(value: Any, variables: dict[str, str]) -> Any:
*"Replace placeholders using process values before manifest values.*. if isinstance(value, str):
def replace(match: re.Match[str]) > str:
name = match.group(1)
if name in os.environ:
return os.environ[name]
if 