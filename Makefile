VENV=.venv
PY=python

venv:
	$(PY) -m venv $(VENV)

install: venv
	$(VENV)/Scripts/Activate.ps1 ; pip install --upgrade pip ; pip install -r requirements.txt

test:
	$(VENV)/Scripts/Activate.ps1 ; pip install pytest ; python -m pytest -q

run:
	$(VENV)/Scripts/Activate.ps1 ; python src/main.py

.PHONY: venv install test run
