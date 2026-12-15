I'"Define dataset keys, required fields, PII, and field types," from collections.abc import Mapping from dataclasses import dataclass from datetime import date
FIELD_TYPES = frozenset(f"STRING", "INT64",
*NUMERIC",
"FLOAT64*,
@dataclass(frozen=True)
class ScdHistory:
ạType 2 history kept by publication.
" current flag"
to retired value and "end date to today's date in
*timezone**)
and inserts the incoming row as the open row (""current_value
"* open_end_date).
A row is open when end date is open end_date or NULL. The strategy supplies
"start date and every other column.
current flag: str = "curr_rec_ind"
start date: str = "start eff dt*
end date: str = "end eff dt*
current_value: str = "y
retired value: str = "N*
open_end date: str = "9999-12-31"
timezone: str = "America/chicago"
I
@property
def columns(self) -→ tuple[str, str, str]:
return (self.current flag, self.start_date, self.end_date)
def_post_init (self) → None:
try:
date. fromisformat (self, open_end_date)
except valueError as error:
raise ValueError(f"open_end_date must be WW-MM-DD: {self.open_end_datelr}") from error
@dataclass(frozen=True)


@dataclass (frozen=True)
class DataContract:
ạiDefine the fields and publication checks a dataset promises consumers.
Business keys must be unique, and required fields must not be null. With history"", the business keys identify an entity and publication keeps its SCD type 2 history.
name: str
business_keys: tuple[str, ...]
required fields: tuple[str, ...] = ()
pii fields: tuple[str, ...] = ()
fields: tuple[tuple[str, str], ...] - ()
history: ScHistory | None = None
def
post init (self) -> None:
if self.history:
if not self.business_keys:
raise ValueError(f®Contract {self.name} history needs business_keys")
overlap = sorted(set(self.history.columns) & set(self.business_keys))
if overlap:
raise ValueError(
f®Contract {self.name] history columns are business keys: {overlap]"
if len(set(self.history.columns)) I=len(self.history.columns):
raise ValueError(f"Contract {self.name) history columns must be distinct")
names = [name for name, _ in self.fields]
if len(set (names)) I= len(names) :
raise ValueError(f"Contract {self.name] declares a field more than once")
unknown = sorted({kind for , kind in self.fields} - FIELD_TYPES)
if unknown:
raise ValueError(f Contract {self.name} uses unknown field types {unknown}i)
if self.fields:
history_columns = set(self.history.columns) if self.history else set()
undeclared = sorted(
set (self.business_keys)
I set (self.required_fields)
| set (self.pii_fields)
| history_columns
set (names)
if undeclared;
raise ValueError(f"Contract {self,name} does not declare fields {undeclared}")

eproperty
def field types(self) -> Mapping[str, str]:
return dict(self fields)

