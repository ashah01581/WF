"""pipeline exceptions, retry classification, and error reporting."'.
> App-cbaa-Comp...•
2
YApp-cbaa-gcp-d...•
3
import logging
> ‚github
from typing import Any
v cbaa

> agp
import requests
> connections

v core
8
logger = logging.getlogger name_
9
> configuration
10
• infrastructure •
11
class PipelineError(Exception):
_init_.py
12
*""Base exception for all pipeline errors."'*
artifact_sta... M
13
bigquery_client...
14
error_handling...
15
class ConnectorError(PipelineError):
* notification_ser...
16
""Raised when a source connector fails to connect or fetch data."".
17
* retry_policy.py


18
pipeline _init_py
19
class RetryableConnectorError(ConnectorError):
20
"Raised when a connector failure may succeed on retry.I.
> lIm
21
> metadata
22
> orchestration
23
class ValidationError(PipelineError):
24
*Raised when schema validation or data quality checks fail.""*
> postagp

> preagp
25
26
_init_py
27
class ReconciliationError(PipelineError):
* sdk.py
28
"""Raised when source-vs-target reconciliation fails."""
> dags
29
> deploy
30

31
RETRYABLE_DOMAIN_ERRORS = (RetryableConnectorError,)


def is_retryable(exc: BaseException) -> bool:
Return whether a transient exception should trigger a retry. "'." if isinstance(exc, requests.Timeout | requests.ConnectionError):
return True
if isinstance(exc, requests.HTTPError):
response = exc.response
return response is not None and (response.status_code == 429 or response.status_code >= 500)
return isinstance(exc, _RETRYABLE_DOMAIN ERRORS)
63
def handle_exception(exc: Exception, **context: Any) -> None:
"Log an exception and notify operations without masking the original error."". logger.error(Pipeline error: %s | context=%s", exc, context, exc_info=exc)
from cbaa.core.infrastructure import notification_service
notification_context = {
**context,
"error®: str (exc),
"error_type: type(exc)._
try:
notification_service.notify("pipeline_error", **notification_context)
except Exception:
# Notification failure must not replace the original pipeline failure.
logger,exception("Failed to notify about pipeline error")


