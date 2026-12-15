"iBuild safe SQL fragments from metadata.
Y App-cbaa-gcp-....•
Validate identifiers and escape values before inserting metadata into SQL.
> github
4
v cbaa

> agp
6
import re
> connections
7
from collections.abc import Iterable
v core
8
> configuration
9
from cbaa.core.infrastructure.error_handling import ValidationError
10
› infrastructure •
11
_IDENTIFIER = re.compile(r*^[A-Za-z_][A-Za-z0-9_]*$*)
• pipeline
12
-TABLE ID = re.compile（r"^（？：［a-z］［a-20-9-］*\-）P［A-Za-z_］［A-Za-Z0-9_］*\-［A-Za-z_］［A-Za-20-9_1*$"）
* _init_.py
13
_CONTROL_CHARACTERS = re.compile(r" [\x00-[x08\x0b\x0c\x0e-\x1f\x7f]")
@ cbsp_layout.py
14

15
* data_contract.py
16
def identifier(name: str, label: str = "column") -> str:
* pipeline_definit...
17
Return
'name**
as a backquoted identifier, or fail if it is not a plain name."'"
* run_context.py
18
if not isinstance(name, str) or not _IDENTIFIER.fullmatch(name):
* sql_building-py
19
raise ValidationError(f"Invalid {label} name: {name!r}i)
@ sql_rendering.py
20
return f" {name}
_init_Py
21
> lIm
22
› metadata
23
def table_id(name: str, label: str = "table") > str:
> orchestration
24
"""Return name**
unchanged if it is a *[project.]dataset.table ID, or fail."*"
25
> postagp
if not isinstance(name, str) or not _TABLE_ID.fullmatch(name):
26
raise ValidationError(fInvalid {label} ID: {namelr})
> preagp
27
return name
_init_Py
28
sdk.py
29
> dags
30
def string_literal(value: str) -> str:
> deploy
31
"Return value as an escaped BigQuery string literal."*.
› strategies
32
if _CONTROL_CHARACTERS. search(value):
> tests
33
34
raise ValidationError("String value contains control characters")
= airflowignore
escaped =
• gitignore
35
value, replace("||", "1111")
36
replace(***, "11°*)
* pyproject.toml
37
„replace("In", "1\n")
i README.md
38

39
•replace("\t", "11t")
= requirements-dev.txt
40
= requirements.txt
41
• 5012.zip
return f* {escaped}*"

