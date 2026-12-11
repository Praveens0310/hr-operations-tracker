import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from datetime import date
import pytest
from hr_tracker.tracker import Employee, Tracker, payroll_input_sheet, ONBOARDING_TASKS, EXIT_TASKS

def make():
    t = Tracker(); t.add(Employee("E001", "Asha Example", "People", "HR Intern", date(2026,12,1))); return t

def test_add_and_duplicate_rejected():
    t = make()
    with pytest.raises(ValueError): t.add(Employee("E001","X","Y","Z",date(2026,1,1)))

def test_onboarding_checklist_progress():
    t = make()
    for task in ONBOARDING_TASKS: t.complete_task("E001", task)
    assert t.checklist_progress("E001") == (len(ONBOARDING_TASKS), len(ONBOARDING_TASKS))
    assert t.pending() == {}

def test_unknown_task_rejected():
    with pytest.raises(KeyError): make().complete_task("E001", "nope")

def test_exit_switches_checklist_and_status():
    t = make(); t.start_exit("E001")
    assert t.employees["E001"].status == "exited"
    assert set(t.employees["E001"].checklist) == set(EXIT_TASKS)

def test_payroll_input_payable_days():
    csv_text = payroll_input_sheet([{"emp_id":"E001","name":"Asha","working_days":22,"present":20,"paid_leave":1,"unpaid_leave":1}])
    assert "E001,Asha,22,20,1,1,21" in csv_text

def test_payroll_input_mismatch_rejected():
    with pytest.raises(ValueError):
        payroll_input_sheet([{"emp_id":"E001","name":"Asha","working_days":22,"present":20,"paid_leave":0,"unpaid_leave":0}])
