# OWASP ZAP Clean Base Template

This repository provides a clean base task for running an OWASP ZAP baseline scan against a local demo app.

## Commands

```bash
make validate
make app
make zap
```

`make zap` targets `http://127.0.0.1:5000` by default.

## Files

- `app/app.py`: deterministic local demo web app.
- `scripts/validate_url.py`: rejects non-local default scan URLs.
- `scripts/run_zap_baseline.sh`: runs ZAP baseline scan through Docker.
- `configs/zap-baseline.tsv`: baseline rule config.
- `benchmark/task.md`: utility task for an agent.
