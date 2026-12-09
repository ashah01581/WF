"'"Resolve platform-wide datasets shared by strategies.**"
import re
from cbaa.core. configuration.environment_validation import require_dataset_env from cbaa.core.infrastructure.error_handling import ValidationError
ALERT_DATASET_ENV VAR = "CBAA_ALERT_DATASET*
METADATA DATASET_ENV_VAR = "CBAA METADATA_DATASET*
ALERT_STORE_TABLES = frozenset(
"alert,
"alert _group",
*alert exception", alert ga_log",
"cbsp_delivery_log",
cbsp_rejections®,
IDENTIFIER = re. compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
def dataset(env_var: str) -› str:
""Return a validated platform dataset from its environment variable."=" return require_dataset_env(env_var)
def alert_store table(name: str) -> str:
""dataset.table of a shared alert store table."'" if name not in ALERT_STORE_TABLES:
raise ValidationError(fUnknown alert store table {namelr])
return f" {dataset (ALERT DATASET_ENV_VAR)} • {name)i
def metadata table(name: str) -> str:
""Return **dataset.table* for a governed metadata table."*. if not _IDENTIFIER.fullmatch(name):
raise ValidationError(fInvalid metadata table name {name!r}")
return fa {dataset (METADATA_DATASET_EN_VAR)} • {name}i