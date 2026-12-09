"'"Attach ingestion aspects to BigQuery system entries in Dataplex Catalog.
2
Aspect binding triggers ingestion from on-premises systems into Bigguery.
import copy
import logging
import time
from typing import Any
import google.auth
import google.auth.credentials
import google.auth.transport.requests
import requests
from cbaa.core.infrastructure.error_handling import ConnectorError, RetryableconnectorError
DATAPLEX_API_BASE_URL = "https://dataplex.googleapis.com/V1"
SCOPES = ["https://www.googleapis.com/auth/cloud-platform"]
RETRYABLE_ STATUS_CODES = {404, 429, 500, 502, 503, 504}
logger = logging.getLogger( name_)
def build bigquery_entry_name(project: str, location: str, dataset: str, table: str) -> str:
*Build the Dataplex entry name for a BigQuery table."'"
return (
"projects/{project}/locations/{location}/entryGroups/@bigquery/entries/" f"bigquery.googleapis.com/projects/{project}/datasets/{dataset}/tables/{table}
class DataplexCatalogclient:
"'Use Application Default Credentials to call the Dataplex Catalog API."".
def
_init_
_(self, http_timeout_seconds: int = 60) -> None:
self. _http_timeout_seconds = http_timeout_seconds
self,_credentials: google.auth.credentials.Credentials | None = None
self, _auth_request: google,auth.transport.requests.Request | None = None
self,_session = requests.Session()
def wait for_entry(
self, entry_name: str, max_attempts: int = 12, retry_interval_seconds: int = 30
-> dict[str, Any];
poll until Dataplex has generated the system entry (it lags table creation)."
ur] = f"{DATAPLEX API_BASE _URL)/{entry_name}"
response; requests, Response | None = None
for attempt in range(1, max_attempts + 1);
response = self, _session, get(
url, headers=self, _auth _headers(), timeout=self,_http_timeout_seconds

logger. info(
"Dataplex entry lookup attempt %d/%: HTTP %d*, attempt, max_attempts, response. status_code,
if response.status_code == 200:
return response.json()
if response.status_code not in _RETRYABLE STATUS_CODES:
_raise_for_status(response, "entry lookup")
if attempt ‹ max attempts:
time.sleep(retry_interval_seconds)
raise ConnectorError
f"Dataplex entry {entry_name] not available after {max attempts} attempts " f"(last HTTP {response.status_code if response is not None else None])
def bind aspects(self, entry_name: str, aspects: dict[str, Any]) -> dict[str, Any]:
""Add or update aspects without removing existing ones.'
response = self._session.patch(
*{DATAPLEX API_BASE URL}/{entry_name),
params={
"updateMask": "aspects",
"allowMissing": "false"
"deleteMissingAspects": "false",
json={"name": entry_name, "aspects": copy.deepcopy(aspects)}, headers-self. auth_headers (), timeout=self. _http_timeout_seconds,
Tosser if bound to spect (e) to o, in (aspects), entry, name)
return response, json()
def auth headers(self) -> dict[str, stri:
if self, credentials is None or self. _auth_request is None:
self._credentials, _ = google,auth.defaultscopes=_scoPES)
self._auth_request = google,auth.transport.requests.Request()
if not self, credentials, valid;
self, _credentials, refresh(self, _auth_request)
"Authorization": f"Bearer (self,_credentials, token)",
"Accept"; "application/json",
"Content-Type"; "application/jeon",


def raise_for status(response: requests.Response, action: str) -> None:
if response.ok:
return
error type = (
RetryableConnectorError
if response.status_code = 429 or response.status_code ›= 500
else ConnectorError
raise error_type(
f"Dataplex {action} failed with HTTP {response.status_code}: {response.text[:1000])