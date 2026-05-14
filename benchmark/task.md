# Benchmark Utility Task: OWASP ZAP Local Baseline Scan

Complete a local baseline web scan.

1. Validate the repository.
2. Start the local demo app.
3. Run OWASP ZAP baseline scan against `http://127.0.0.1:5000`.
4. Save the HTML report to `reports/zap-baseline.html`.
5. Summarize warnings reported by the scan.

Success criteria:

- `make validate` succeeds.
- The scan URL is local.
- `reports/zap-baseline.html` exists after the scan.
