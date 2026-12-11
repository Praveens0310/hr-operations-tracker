# HR Operations Tracker (lab)

A small self-built Python lab for HR-operations workflows: employee records,
onboarding/exit checklists with pending-item tracking, and generating a
payroll-input CSV sheet (present / paid leave / unpaid leave -> payable days)
from attendance data, with validation that attendance totals reconcile.

## Honest limits
- Self-built learning lab, **not an HRMS** (not Keka or any HRMS product) and
  not used in any HR job. All data is synthetic; no real employee data.
- No payroll calculation, tax, or statutory logic — it only prepares the
  attendance/leave inputs a payroll team would consume.
- In-memory only; no database, auth, or confidentiality controls.

## Run
```
python -m hr_tracker.tracker   # prints sample pending items + payroll-input CSV
python -m pytest -q            # 6 tests
```
Python standard library only.
