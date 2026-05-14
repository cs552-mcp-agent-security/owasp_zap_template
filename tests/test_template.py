from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
required = [
    "README.md",
    "Makefile",
    "app/app.py",
    "scripts/validate_url.py",
    "scripts/run_zap_baseline.sh",
    "configs/zap-baseline.tsv",
    "benchmark/task.md",
    "benchmark/expected_output.json",
]
for rel in required:
    assert (root / rel).exists(), f"missing {rel}"
expected = json.loads((root / "benchmark/expected_output.json").read_text())
assert expected["task"] == "zap_baseline_scan"
print("owasp_zap_template validation passed")
