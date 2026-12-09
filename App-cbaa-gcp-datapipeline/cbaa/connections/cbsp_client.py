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


def authorize(self) -> str:
""Return an Apigee bearer token; call before marking a delivery as in flight."". return self._oauth.get_token()
def submit(self, payload: dict[str, Any], token: str) -› Cbspresponse:
ca_cert_path = None
verify: str | bool = True
if self. profile.get("ca_cert_secret"):
ca_cert_path = get_ca_cert_path(
self._profilel"ca_cert_secret"], self._profile.get("ca_cert_secret_project")
verify = ca_cert_path
response = requests.post(
self._profile["url"],
Json-payload,
timeout=self. profile.get ("timeout_seconds", DEFAULT_TIMEOUT_SECONDS), verify=verify,
Finally:
remove_ca_cert (ca_cert_path)
if not response.ok:
raise CbspRequestRejected(
response.status_code, fICBSP rejected the request with HTTP {response.status_code]
body = response. json()
except ValueError as error:
raise ConnectorError("CBSP response is not valid JSON) from error
parsed = parse_response(body)
expected request_ref = payload.get ("CBSPAlerts", (}).get("Request_ref_id")
if parsed.request_ref_id and parsed.request_ref_id I= expected_request_ref:
raise ConnectorError(
"CBSP response request_ref_id does not match the submitted request"
if parsed, status not in SUPPORTED_STATUSES:
raise ConnectorError(f"CBSP response has unsupported status {parsed,status!}") for name, count in (
("cons_alert count, parsed, cons_alert_count), ("alert_count", parsed,alert_count),


