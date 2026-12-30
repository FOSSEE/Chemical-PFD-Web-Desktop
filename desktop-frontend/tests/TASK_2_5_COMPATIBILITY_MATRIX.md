# Task 2.5 ? Web <-> Desktop Data Compatibility Matrix

## Confirmed Serialization Entry Points
- Desktop export/backend state: `src/canvas/export.py` (`serialize_canvas_state`, `save_canvas_state`, `load_canvas_from_project`)
- Desktop widget/connection dicts: `src/component_widget.py` (`to_dict`), `src/connection.py` (`to_dict`)
- Web schema/storage: `../web-frontend/src/components/Canvas/types.ts`, `../web-frontend/src/utils/projectStorage.ts`

## Field Compatibility Matrix
| Field / Concept | Desktop Export/Load | Web Types/Storage | Status & Notes |
| --- | --- | --- | --- |
| Item ID & Library Ref | 1-based `id`, `component_id`, `component.id` | `id`, `component_id` | Compatible; missing `s_no` skips item on save |
| Position & Size | `x`, `y`, `width`, `height`, `scaleX`, `scaleY` | `x`, `y`, `width`, `height`, `scaleX`, `scaleY` | Clamped on load if `< native_w`/`native_h` |
| Rotation | `rotation` (`rotation_angle`) | `rotation` | Compatible; verify angle sign/pivot |
| Labels & Counters | `label` -> `normalize_component_label` | `label`, `sequence` | Updates `canvas.label_data` counts on load |
| Grips & Sides | `_get_grip_side` (Web `y=100` top / `y=0` bottom) | `grips` (`side`) | Compatible convention; fallback to `right` |
| Connections & Waypoints | `sourceItemId`, `targetItemId`, grip indices, `waypoints` | `sourceItemId`, `targetItemId`, grip indices, `waypoints` | Exported as `waypoints`, but load recomputes path |
| Unknown / Extra Fields | Dropped on `serialize_canvas_state` & load | Not guaranteed | Risk: round-trip drops custom metadata |

## Shared Sample Artifact
- `tests/samples/sample_pfd_roundtrip.json`
