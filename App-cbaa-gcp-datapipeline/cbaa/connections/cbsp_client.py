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


if count is not None and count ‹ 0:
raise ConnectorError(f'CBSP response {name} cannot be negative")
count_details = payload.get("CBSPAlerts", (}).get ("countDetails", {})
expected_counts = f
"cons_alert_count": count details.get ("ConsAlertscount"),
"alert_count": count details.get ("Alertscount"),
for name, count in ( (*cons_alert count", parsed. cons alert_count), ("alert count, parsed.alert_count),
expected = _optional_int (expected_counts[name])
if count is not None and expected is not None and count › expected:
raise ConnectorError(f"CBSP response {name} exceeds the submitted count)
return parsed
def parse_response(body: Any)
-> CbspResponse:
*parse the CBSP intake response used by the legacy payload transfer job."*" if not isinstance(body, dict) or not body.get("status"): raise ConnectorError(CBSP response is missing statust)
summary = body.get (process_summary) or f}
issues = body.get("data_quality_issues_details®) or Il if not isinstance(summary, dict) or not isinstance(issues, list): raise ConnectorError(CBSP response has an unexpected structure")
return CbspResponse(
request_ref_id-body.get ("request_ref_id"), status-str (body ["status"]) •strip(), cons alert_count=_optional_int (summary.get ("proc_cons_alerts_count")), alert count-optional_int (summary.get ("proc_alerts_count)), start_time=summary.get ('start time*), end time=summary.get ("end_time"), rejections-tuple(
cbspRejection(str(issue.get("cons_alert_id")), issue.get("error_message"))
for issue in issues
if isinstance(issue, dict) and issue.get (cons_alert ida) is not None
_optional_int(value; Any) → int| None: if value in (None, ¿):
return None
try;
return int (value)
except (TypeError, ValueError) as error!
raise ConnectorError(fACBSP response count is not numeric: {valueir]") from error

