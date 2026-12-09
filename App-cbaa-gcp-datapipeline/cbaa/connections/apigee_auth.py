-cbaa-gep-datapipeline > cbaa > connections > @ apigee_auth.py
1
*Apigee Auth tokens and Secret Manager helpers for the CBSP client."*"
2
З
4
5
import base64
import os import tempfile import time
from pathlib import Path
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
'import requests
from cbaa.core.configuration.runtime_config import secret_text from cbaa.core.infrastructure.error_handling import (
connectorError, RetryableConnectorError, ValidationError,
from cbaa.core.infrastructure.retry_policy import with_retry
DEFAULT_TIMEOUT_SECONDS = 30
DEFAULT_EXPIRES_IN_SECONDS = 1800
TOKEN_REFRESH_BUFFER_SECONDS = 60

class ApigeeAuthclient:
""Request Apigee client-credentials tokens and reuse one until it nearly expires."'." def
init (self, profile: dict[str, str]) -> None: if not profile:
raise ValidationError("Apigee profile is required")
self_profile = profile
self._token: str | None = None
self._token_expires_at = 0.0
def get client id(self) -> str:
| return self._secret("client id secret")
@with retryO
def get_token(self) -> str:
if self._token and time.monotonic() ‹ self._token_expires at:
return self._token
client id = self. secret ("client id secret*)
client_secret = self._secret ('client_secret_secret")
token_url = self. profile.get(token_url)
if not token url:
raise ValidationError("Apigee profile must provide token_url")
timeout = self. _profile.get("timeout_seconds", DEFAULT_TIMEOUT_SECONDS)
if not isinstance(timeout, int) or isinstance(timeout, bool) or timeout ‹ 1: raise ValidationError(Apigee timeout_seconds must be a positive integer®)
ca_cert_path = None
verify: str | bool = True
ca_cert_secret = self. profile.get (ca_cert_secret*)
if ca_cert_secret:
ca_cert_path = get_ca_cert_path(
ca_cert_secret, self._profile.get ("ca_cert_secret_project")
verify = ca_cert_path
try:
return self, request_token(token url, client_id, client_secret, timeout, verify)
finally:
remove_ca_cert (ca_cert_path)
_secret (self, key; str) -> str;
secret_id = self, profile, get (key)
if not secret id;.
label = "client ID secret" if key = "client id_secret" else key
raise ValidationError(fApigee profile must provide (label]")
project = self, _profile,get (f"{key) _project") or self, profile,get ("secret_project")
return get_secret_value(secret_id, project)

def _request_token( self, token_url: str, client id: str, client_secret: str, timeout: int,
verify: str | bool,
•>Str：
response = requests.post (
token_url, data=("grant_type": "client_credentials"}, auth-(client_id, client_secret), timeout-timeout, verify-verify,
response.raise_for_status()
except requests.HTTPError as error:
status = error.response.status_code if error.response is not None else None
retryable = status is not None and (status == 429 or status ›= 500)
error_type = RetryableConnectorError if retryable else ConnectorError
raise error_type(f"Apigee token request failed: {error]") from error
payload = response.json()
token = payload.get ('access_token")
expires_in = int (payload.get ("expires_in", DEFAULT_EXPIRES_IN_SECONDS))
except (TypeError, ValueError, AttributeError) as error:
raise ConnectorError(Apigee token response is invalidi) from error
if not isinstance(token, str) or not token or expires_in ‹ ø: raise ConnectorError(Apigee token response is invalid®)
self. _token = token
self._token_expires_at = time.monotonic() + max(
0, expires_in - TOKEN_REFRESH_BUFFER_SECONDS
return token
def get secret_value(secret_id: str, secret_project: str | None) -> str:
Return the latest value of a Secret Manager secret. on. try:
return secret_text (secret_id, secret_project)
except ValidationError as error:
raise ConnectorError(str(error)) from error

def get_ca_cert_path(secret_id: str, secret_project: str None) -> str:
**"'Write a base64-encoded CAbundle from Secret Manager to a temporary PEM file.""
cert_bytes = base64. b64decode(get_secret_value(secret_id, secret_project), validate-True)
with tempfile.NamedTemporaryFile(
mode-"wb', prefix-"apigee-ca-", suffix-".pem", delete-False
) as cert_file:
cert_file.write(cert_bytes)
cert_path = Path(cert_file.name)
os.chmod (cert_path, 00600)
return str (cert_path)

def remove_ca_cert (path: str | None) -> None:
if path:

try:
Path(path).unlink(missing_ok-True)
except OSError:
pass
