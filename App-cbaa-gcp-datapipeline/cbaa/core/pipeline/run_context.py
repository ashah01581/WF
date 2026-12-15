" Resolve the business date and identity of an Airflow run.'
2
З
4
5
from datetime import date, datetime from typing import Any from zoneinfo import ZoneInfo
6
7
8
# Preserve the Chicago business date used by legacy Autosys schedules.
CBAA TIMEZONE = ZoneInfo(® America/Chicago®)
9
10
11
12
13
14
15
def business date(context: dict[str, Any]) -> date:
"Return the run's business date (legacy rundate) in the CBAA time zone.""
run time: datetime = context.get ("data_interval_end") or context["logical_date"]
return run_time.astimezone(CBAA_TIMEZONE) .date()
16
17
18
19
def run_id(context: dict[str, Any]) -› str:
return str(context.get ("run_id") or context["ti"].run_id)

