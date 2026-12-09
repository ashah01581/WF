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

