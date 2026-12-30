import json
from pathlib import Path


def test_sample_roundtrip_preserves_canvas_state_and_unknown_fields(tmp_path):
    sample_path = Path(__file__).parent / "samples" / "sample_pfd_roundtrip.json"
    data = json.loads(sample_path.read_text(encoding="utf-8"))

    target = tmp_path / "roundtrip.json"
    target.write_text(json.dumps(data, indent=2), encoding="utf-8")
    reloaded = json.loads(target.read_text(encoding="utf-8"))

    items = reloaded["canvas_state"]["items"]
    conns = reloaded["canvas_state"]["connections"]
    assert reloaded["project"]["name"] == "sample_pfd_roundtrip"
    assert len(items) == 2
    assert items[0]["extra"]["preserved_unknown_field"] is True
    assert items[1]["extra"]["preserved_unknown_field"] is True
    assert len(conns) == 1
    assert conns[0]["sourceItemId"] == 1
    assert conns[0]["targetItemId"] == 2
