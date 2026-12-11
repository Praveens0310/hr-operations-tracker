"""Employee records, onboarding/exit checklists, attendance -> payroll-input sheet.

Self-built learning lab with synthetic data. Not an HRMS; no real employee data.
"""
from __future__ import annotations
import csv, io
from dataclasses import dataclass, field
from datetime import date

ONBOARDING_TASKS = ["offer letter issued", "ID proof collected", "bank details collected",
    "laptop/assets assigned", "email & tools access created", "induction scheduled",
    "buddy assigned", "policy acknowledgement signed"]
EXIT_TASKS = ["resignation acknowledged", "last working day confirmed", "assets returned",
    "access revoked", "exit interview scheduled", "full-and-final inputs shared with payroll"]

@dataclass
class Employee:
    emp_id: str; name: str; department: str; role: str; joining_date: date
    status: str = "active"  # active | exited
    checklist: dict = field(default_factory=dict)
    def __post_init__(self):
        if not self.checklist:
            self.checklist = {t: False for t in ONBOARDING_TASKS}

class Tracker:
    def __init__(self): self.employees = {}
    def add(self, emp):
        if emp.emp_id in self.employees: raise ValueError(f"duplicate emp_id {emp.emp_id}")
        self.employees[emp.emp_id] = emp; return emp
    def complete_task(self, emp_id, task):
        emp = self.employees[emp_id]
        if task not in emp.checklist: raise KeyError(task)
        emp.checklist[task] = True
    def checklist_progress(self, emp_id):
        c = self.employees[emp_id].checklist
        return sum(c.values()), len(c)
    def start_exit(self, emp_id):
        emp = self.employees[emp_id]; emp.status = "exited"
        emp.checklist = {t: False for t in EXIT_TASKS}
    def pending(self):
        return {eid: [t for t, done in e.checklist.items() if not done]
                for eid, e in self.employees.items() if not all(e.checklist.values())}

def payroll_input_sheet(attendance):
    """attendance: iterable of dicts {emp_id, name, working_days, present, paid_leave, unpaid_leave}.
    Returns CSV text of payroll inputs (payable days = present + paid leave). Validates totals."""
    out = io.StringIO(); w = csv.writer(out)
    w.writerow(["emp_id", "name", "working_days", "present", "paid_leave", "unpaid_leave", "payable_days"])
    for r in attendance:
        total = r["present"] + r["paid_leave"] + r["unpaid_leave"]
        if total != r["working_days"]:
            raise ValueError(f"{r['emp_id']}: present+leave {total} != working_days {r['working_days']}")
        if min(r["present"], r["paid_leave"], r["unpaid_leave"]) < 0:
            raise ValueError(f"{r['emp_id']}: negative attendance value")
        w.writerow([r["emp_id"], r["name"], r["working_days"], r["present"],
                    r["paid_leave"], r["unpaid_leave"], r["present"] + r["paid_leave"]])
    return out.getvalue()

def sample_data():
    t = Tracker()
    t.add(Employee("E001", "Asha Example", "People", "HR Intern", date(2026, 12, 1)))
    t.add(Employee("E002", "Ravi Sample", "Engineering", "SDE Intern", date(2026, 12, 1)))
    for task in ONBOARDING_TASKS[:5]: t.complete_task("E001", task)
    att = [{"emp_id": "E001", "name": "Asha Example", "working_days": 22, "present": 20, "paid_leave": 1, "unpaid_leave": 1},
           {"emp_id": "E002", "name": "Ravi Sample", "working_days": 22, "present": 22, "paid_leave": 0, "unpaid_leave": 0}]
    return t, att

if __name__ == "__main__":
    t, att = sample_data()
    print("Pending checklist items:", t.pending())
    print(payroll_input_sheet(att))
