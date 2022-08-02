import json
import tempfile
from pathlib import Path

from cipherpilot import templates


def test_load_templates_from_custom_file() -> None:
    payload = {"templates": [{"name": "custom"}, {"name": "second"}]}
    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as tmp_file:
        json.dump(payload, tmp_file)
        tmp_file.flush()
        custom_path = Path(tmp_file.name)
    try:
        loaded = templates.load_templates(custom_path)
        assert [item["name"] for item in loaded] == ["custom", "second"]
    finally:
        custom_path.unlink(missing_ok=True)


def test_summarize_templates_titles() -> None:
    data = [{"name": "alpha"}, {"name": "beta"}]
    summary = templates.summarize_templates(data)
    assert summary == "alpha, beta"
