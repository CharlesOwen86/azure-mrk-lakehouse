# Contributing

Thanks for improving this lakehouse. Keep changes small, tested, and free of secrets.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
make install
```

Copy examples, never commit the filled-in files:

```bash
cp .env.example .env
cp terraform/terraform.tfvars.example terraform/terraform.tfvars
```

## Checks to run locally

```bash
make lint
make test
make scan
python -m lakehouse run
```

GitHub Actions runs Ruff + Pytest + `python -m lakehouse scan` + a local bronze→silver→gold run, then a second job with `terraform fmt -check` and `terraform validate`. Unit tests must pass without Azure credentials, a Databricks cluster, or a Terraform binary. CI must not `terraform apply`.

## Project conventions

- Domain is **Cedar & Tide Outfitters**, an original on-prem SQL source. Do not add AdventureWorks / Netflix / Udemy dump tables.
- `lakehouse/` is the local file-lake mock (JSONL). `notebooks/` is the PySpark that runs on Databricks against Delta.
- `adf/` is Git-style factory JSON (self-hosted IR, Lookup + ForEach copy, Databricks notebooks, Synapse proc).
- Terraform flags (`enable_resource_group`, `enable_storage`, `enable_data_factory`, `enable_databricks`, `enable_synapse`, `enable_key_vault`, `enable_rbac`) default **false**.
- Secret **names** only. Values belong in Key Vault after you apply IaC yourself.

## Pull requests

1. Branch from `main`.
2. Include tests for ingest, bronze/silver/gold, ADF JSON, scan, or Terraform flag changes.
3. Describe whether you touched the local mock, Databricks notebooks, ADF, Synapse SQL, Power BI measures, or Azure Terraform.
