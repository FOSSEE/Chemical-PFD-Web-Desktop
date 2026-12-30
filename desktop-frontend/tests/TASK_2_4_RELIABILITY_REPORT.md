# Task 2.4 ? Desktop Application (PyQt) Reliability Report

## Environment & Setup
- Python: 3.13.7
- Venv: desktop-frontend/.venv
- Branch: fix/desktop-ui-and-tests

### requirements.txt
```text
PyQt5
requests
pandas
openpyxl
PyMuPDF
xlsxwriter
reportlab
```

### qt.conf
```text
[Paths]
Plugins = /Users/shubhamkayande/Documents/FOSSE-PFD/Chemical-PFD-Web-Desktop/.venv/lib/python3.11/site-packages/PyQt5/Qt5/plugins
```

## Module Import Smoke Check
- Imported cleanly: 27
- Import errors: 0

## Workflow Checklist (Pending Execution & Evidence)
- [ ] Launch from clean setup & verify auth/welcome/login/signup screens
- [ ] Create / open / save / close projects
- [ ] Component placement, selection, move, resize, rotate, delete
- [ ] Grips/ports, pipes, labels, zoom, pan, fit-to-screen
- [ ] Undo/redo & keyboard shortcuts
- [ ] Properties panel validation
- [ ] Multi-diagram/tab state leakage
- [ ] Large-diagram freezes, crashes, memory
- [ ] Packaging / installer / build review

## Packaging & Build Audit
- No `.spec`, `pyproject.toml`, `setup.py`, `Dockerfile`, or installer scripts found in `desktop-frontend/`.

## Save / Load & Serialization Hooks in `src/`
- `src/api_client.py:174`: `GET /api/project/`
- `src/api_client.py:176`: `url = f"{app_state.BACKEND_BASE_URL}/api/project/"`
- `src/api_client.py:202`: `Fetch a single project by ID`
- `src/api_client.py:203`: `GET /api/project/<id>/`
- `src/api_client.py:205`: `url = f"{app_state.BACKEND_BASE_URL}/api/project/{project_id}/"`
- `src/api_client.py:217`: `print(f"[API ERROR] Failed to fetch project: {resp.status_code}")`
- `src/api_client.py:220`: `print(f"[API ERROR] Failed to fetch project: {e}")`
- `src/api_client.py:227`: `Create a new project on the backend`
- `src/api_client.py:228`: `POST /api/project/`
- `src/api_client.py:229`: `Returns the created project data including ID`
- `src/api_client.py:231`: `url = f"{app_state.BACKEND_BASE_URL}/api/project/"`
- `src/api_client.py:250`: `# Backend returns: {"message": "...", "project": {...}}`
- `src/api_client.py:251`: `return data.get("project")`
- `src/api_client.py:253`: `print(f"[API ERROR] Failed to create project: {resp.status_code}")`
- `src/api_client.py:257`: `print(f"[API ERROR] Failed to create project: {e}")`
- `src/api_client.py:264`: `Update an existing project on the backend`
- `src/api_client.py:265`: `PUT /api/project/<id>/`
- `src/api_client.py:267`: `url = f"{app_state.BACKEND_BASE_URL}/api/project/{project_id}/"`
- `src/api_client.py:288`: `print(f"[API ERROR] Failed to update project: {resp.status_code}")`
- `src/api_client.py:292`: `print(f"[API ERROR] Failed to update project: {e}")`
- `src/api_client.py:299`: `Delete a project`
- `src/api_client.py:300`: `DELETE /api/project/<id>/`
- `src/api_client.py:302`: `url = f"{app_state.BACKEND_BASE_URL}/api/project/{project_id}/"`
- `src/api_client.py:314`: `print(f"[API ERROR] Failed to delete project: {resp.status_code}")`
- `src/api_client.py:317`: `print(f"[API ERROR] Failed to delete project: {e}")`
- `src/app_state.py:14`: `# Project loading`
- `src/app_state.py:18`: `# project state`
- `src/canvas/commands.py:181`: `"""Saves project - ONLY for legacy .pfd files."""`
- `src/canvas/commands.py:189`: `"""Opens project from .pfd file."""`
- `src/canvas/commands.py:201`: `"There are unsaved changes in the current project.\nWould you like to save them before closing?",`
- `src/canvas/commands.py:220`: `QMessageBox.critical(canvas, "Error", "Failed to save project.")`
- `src/canvas/commands.py:230`: `canvas, "Save Project", "",`
- `src/canvas/commands.py:243`: `# Delete if it was a new unsaved project ---`
- `src/canvas/commands.py:245`: `print(f"[CLOSE] Discarding new project {canvas.project_id}. Deleting from backend...")`
- `src/canvas/commands.py:252`: `# Usually, if you open a new project and close it immediately without touching it (is_modified=False),`
- `src/canvas/commands.py:253`: `# you probably don't want to keep that empty project ID.`
- `src/canvas/commands.py:255`: `print(f"[CLOSE] Discarding empty/untouched new project {canvas.project_id}.")`
- `src/canvas/export.py:42`: `"Untitled Project",`
- `src/canvas/export.py:84`: `c_dict = comp.to_dict()`
- `src/canvas/export.py:154`: `print("[EXPORT ERROR] No project ID. Cannot save.")`
