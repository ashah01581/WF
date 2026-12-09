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