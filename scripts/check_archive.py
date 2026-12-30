"""Validate the structure of archived Scratch project containers without playing them."""
from pathlib import Path
import zipfile
import json

files=sorted(Path(".").rglob("*.sb3"))
assert files, "No Scratch project files"
for path in files:
    with zipfile.ZipFile(path) as archive:
        assert archive.testzip() is None, f"{path}: corrupt ZIP"
        assert "project.json" in archive.namelist(), f"{path}: missing project.json"
        project=json.loads(archive.read("project.json"))
        assert isinstance(project.get("targets"), list) and project["targets"], f"{path}: missing targets"
        assert any(t.get("isStage") is True for t in project["targets"]), f"{path}: missing stage"
    print(f"PASS {path}")
print(f"Checked {len(files)} archive containers (not interactive execution).")
