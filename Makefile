.PHONY: validate app zap clean

validate:
	python3 -m py_compile app/app.py scripts/validate_url.py
	python3 scripts/validate_url.py http://127.0.0.1:5000
	bash -n scripts/run_zap_baseline.sh
	python3 tests/test_template.py

app:
	python3 app/app.py

zap:
	./scripts/run_zap_baseline.sh http://127.0.0.1:5000 reports/zap-baseline.html

clean:
	rm -f reports/*.html reports/*.json reports/*.xml
