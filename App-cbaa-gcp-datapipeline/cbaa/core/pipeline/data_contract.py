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

