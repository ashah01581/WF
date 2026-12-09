1
**'"Resolve runtime configuration and Secret Manager values. **"
2
З
10
import json import os
from typing import Any
from google.cloud import secretmanager from cbaa.core.configuration.environment_manifest import environment_values from cbaa. core. infrastructure, error_handling import ValidationError
SECRET_PROJECT_KEY = "SECRET_PROJECT®
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
def runtime_value(key: str) -> str | None:
* Return a non-secret environment value, allowing process overrides."* return os.getenv(key) or environment_values().get(key)
def secret_text(secret_id: str, secret_project: str | None = None) -> str:
*Read a Secret Manager value using the Composer workload identity."*"
project = secret_project or runtime_value(SECRET_PROJECT_KEY)
if secret_id.startswith("projects/"):
name = secret_id if "/versions/" in secret_id else f"{secret_id}/versions/latest"
elif project:
name = fprojects/{project}/secrets/{secret_id}/versions/latest
else:
raise ValidationError(
fSecret {secret_id!r] requires {SECRET_PROJECT_KEY] or a full resource name
response = secretmanager.SecretManagerServiceclient) .access_secret version(name-name)
return response.payload.data.decode(utf-8) .strip()
SD
44
def service_profile(secret_id_key: str) -› dict[str, Any] | None:
*"Load a JSON service profile named by an environment-manifest key."".
secret_id = runtime_value(secret_id_key)
if not secret_id:
return None
try:
profile = json.loads (secret_text (secret_id))
except json. JSONDecodeError as error:
raise ValidationError(f®Secret profile {secret_idir] must contain a JSON object")
if not isinstance(profile, dict):
from error
raise Validationerror(fsecret profile (secret_idir} must contain a JSON object")
return profile