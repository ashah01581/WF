ẠạiDefine the legacy CBSP alert intake layout.
2
3
Field names, order, and spellings match postagp_09_cbsp_export_json. sas".
4
5
CONS ALERT FIELDS = (.
39
40
41
42
79
80
81
82
83
84
85
86
87
88
89
ALERT_ARRAY = Alert®
> ALERT_FIELDS = (***
PAYLOAD FIELDS = frozenset ((*CONS_ALERT_FIELDS, *ALERT_FIELDS})
# Legacy CBSP export constants.
INTAKE_SOURCE = ROSA"
ALERT_ID_PREFIX = ""SFE"
CONS_ALERT_ID PREFIX = "AE" # Strip this prefix when matching CBSP rejections.
# Legacy export-job * status* value for released alerts.
EXPORT_STATUS_CODE = RI

