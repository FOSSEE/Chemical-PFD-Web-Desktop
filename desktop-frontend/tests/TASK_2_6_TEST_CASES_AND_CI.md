# Task 2.6 ? Desktop Test Cases, Execution Results & CI Notes

## Existing CI Workflow
- `.github/workflows/integrate.yml`

## Commands & Actual Results
- `pytest desktop-frontend-UnitTests -v`: 80 passed, 0 failed (baseline)
- `pytest tests -v` (baseline): 2 passed, 5 failed
- `pytest tests -v` (after `Connection.calculate_path` & `DummyComponent.parent` guard): 6 passed, 1 failed (`test_validation_rejects_large_endpoint_offset_from_ports`)
- Note: Duplicate `test_export.py` exists in both `tests/` and `desktop-frontend-UnitTests/`, so run each directory explicitly rather than bare `pytest`.

## Desktop Test Case Matrix
| ID | Category | Preconditions | Steps | Expected | Status |
| --- | --- | --- | --- | --- | --- |
| DT-2.4-01 | Smoke / Regression | `.venv` active | Import all `src` modules | 0 import errors | PASS (27/27) |
| DT-2.6-01 | Routing | `DummyComponent` + `Connection` | Run `tests/test_connection_routing.py` | Paths snap & avoid obstacles | PASS |
| DT-2.6-02 | Validation Boundary | Offset endpoints (7px) | Run `test_validation_rejects_large_endpoint_offset_from_ports` | Known mismatch (`GraphValidator` checks degree only) | OPEN |
| DT-2.5-01 | Integration / Round-Trip | `tests/samples/sample_pfd_roundtrip.json` | Write to `tmp_path` & reload | State, connections & `extra` preserved | ADDED |
