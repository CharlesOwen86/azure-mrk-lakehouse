PYTHON ?= python
TERRAFORM ?= terraform

.PHONY: help install test lint fmt ingest run scan tf-fmt tf-validate

help:
	@echo "install      pip install requirements-dev.txt"
	@echo "test         pytest (no Azure, no Spark)"
	@echo "lint         ruff check"
	@echo "fmt          ruff format"
	@echo "ingest       sample CSVs -> local bronze"
	@echo "run          bronze -> silver -> gold locally"
	@echo "scan         fail on committed secrets"
	@echo "tf-fmt       terraform fmt -check (skipped if terraform missing)"
	@echo "tf-validate  terraform init -backend=false && validate"

install:
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -r requirements-dev.txt

test:
	$(PYTHON) -m pytest

lint:
	$(PYTHON) -m ruff check .

fmt:
	$(PYTHON) -m ruff format .

ingest:
	$(PYTHON) -m lakehouse ingest

run:
	$(PYTHON) -m lakehouse run

scan:
	$(PYTHON) -m lakehouse scan

tf-fmt:
	@$(TERRAFORM) -chdir=terraform fmt -check -recursive

tf-validate:
	$(TERRAFORM) -chdir=terraform init -backend=false
	$(TERRAFORM) -chdir=terraform validate
