***CBSP alert intake REST API accessed through Apigee.**W from dataclasses import dataclass from typing import Any
import requests
from cbaa. connections. apigee_auth import Apigeouthclient, get ca_cert path, remove_ca_cert from cbaa.core.infrastructure. error_handling import ConnectorError, ValidationError
DEFAULT_TIMEOUT_SECONDS = 300
SUPPORTED_STATUSES = frozenset ("VALIDATION_SUCCESS", "PARTIAL_SUCCESS", "VALIDATION_ FAILURE"])
class CbspRequestRejected(ConnectorError):
CBSP answered with an HTTP error, so the payload was not accepted.*. def init (self, status_code: int, message: str) -> None:
super().init (message)
self.status_code = status_code
@dataclass(frozen=True)
class CbspRejection:
cons_alert_id: str
error_message: str | None
@dataclass(frozen=True)
class CbspResponse:
request_ref_id: str | None status: str
cons_alert_count: int | None alert_count: int | None start_time: str | None end time: str | None
rejections: tuple[cbspRefection, ...]
class cbspclient:
"submit alert payloads to CBSP; each call sends the request exactly once."""
init_€))
self, profile: dict[str, Any], oauth_client: Apigeeouthclient | None = None
> None;
if not profile, get ("url);
raise ValidationError("CBSP profile must provide url)
self, profile = profile
self, _pauth = oauth_client or Apigeouthclient (profile,get ("apigee") or (])



