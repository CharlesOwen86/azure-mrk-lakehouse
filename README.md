# Cedar & Tide Outfitters — Azure lakehouse

Original recreation of the **architecture** in Mr. K Talks Tech’s playlist [End to End Azure Data Engineering Real Time Project](https://www.youtube.com/watch?v=mECDWTYiKp4&list=PLrG_BXEk3kXx6KE4nBmhf6QwSHMbznP2W) (`PLrG_BXEk3kXx6KE4nBmhf6QwSHMbznP2W`).

This repository is **original code**. It does **not** copy the [Udemy paid course](https://www.udemy.com/course/end-to-end-azure-data-engineering-real-time-project/), AdventureWorks dumps, or buymeacoffee sources. The fictional source system is a Pacific Northwest marine wholesale co-op: **Cedar & Tide Outfitters**.

Local path: **no Azure apply**. Terraform flags default **false**. GitHub Actions runs **ruff, pytest, a secret scan, a local bronze→silver→gold run, and `terraform fmt` + `validate`**. It never runs `plan` or `apply`.

## Architecture

```mermaid
flowchart LR
  subgraph OnPrem["On-prem SQL Server"]
    SQL["CedarTide catalog\nCoOpMember / GearItem / SalesTicket"]
  end

  subgraph Ingest["Azure Data Factory"]
    SHIR["Self-hosted IR"]
    Lookup["Lookup IngestManifest"]
    ForEach["ForEach Copy"]
    KvRef["Key Vault secret names"]
  end

  subgraph ADLS["ADLS Gen2"]
    Bronze["bronze parquet"]
    Silver["silver Delta"]
    Gold["gold Delta star"]
  end

  subgraph Transform["Azure Databricks"]
    Mount["abfss / optional mount"]
    B2S["PySpark bronze to silver"]
    S2G["PySpark silver to gold"]
  end

  subgraph Serve["Serve + report"]
    Synapse["Synapse serverless views"]
    PBI["Power BI"]
  end

  subgraph Gov["Governance"]
    Entra["Entra ID groups + RBAC"]
    KV["Key Vault"]
  end

  SQL --> SHIR --> Lookup --> ForEach --> Bronze
  KvRef -.-> SHIR
  Bronze --> B2S --> Silver --> S2G --> Gold
  Mount --> B2S
  Gold --> Synapse --> PBI
  Entra --- KV
  KV -.-> Ingest
```

Medallion containers: `bronze/`, `silver/`, `gold/`. Local mock uses JSONL under `data/lake/`.

## How to run locally without Azure

Unit tests and the file-lake demo need only Python 3.10+. **No Terraform binary, no Azure account, no keys, no Spark.**

```powershell
cd C:\Users\thoma\OneDrive\Documents\data-projects\azure-mrk-lakehouse
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements-dev.txt
copy .env.example .env
python -m pytest
python -m lakehouse ingest
python -m lakehouse run
python -m lakehouse scan
```

`run` loads `sample_data/*.csv` into bronze (ADF Copy mock), cleans into silver, and builds gold facts/dims.

On Databricks, import `notebooks/` and point them at `abfss://bronze@<account>.dfs.core.windows.net` (see `notebooks/00_paths.py`). ADF pipelines in `adf/` orchestrate Copy → notebooks → Synapse `usp_refresh_gold_views`.

Terraform on a machine that has the CLI (CI installs it):

```powershell
cd terraform
terraform init -backend=false
terraform fmt -check -recursive
terraform validate
# flags default false — nothing is created
```

## Playlist map

| Part | Video | Repo |
| --- | --- | --- |
| 1 | [Project overview](https://www.youtube.com/watch?v=mECDWTYiKp4) `mECDWTYiKp4` | this README |
| 2 | [Environment setup](https://www.youtube.com/watch?v=1syHqGGTkIo) `1syHqGGTkIo` | `terraform/` |
| 3–4 | [Ingestion 1](https://www.youtube.com/watch?v=vJhEUajQsE8) / [2](https://www.youtube.com/watch?v=i9rRASHXp0c) | `adf/`, `sql/`, `sample_data/` |
| 5 | [Mount the lake](https://www.youtube.com/watch?v=ntPEok2PZeI) `ntPEok2PZeI` | `notebooks/00_paths.py` |
| 6–7 | [Transform 2](https://www.youtube.com/watch?v=OsIhBazfLKE) / [3](https://www.youtube.com/watch?v=pey5GD-hWu0) | `notebooks/01_bronze_to_silver.py`, `02_silver_to_gold.py`, `lakehouse/` |
| 8 | [Synapse load](https://www.youtube.com/watch?v=FFS04NzZbm0) `FFS04NzZbm0` | `sql/synapse/` |
| 9 | [Power BI](https://www.youtube.com/watch?v=7XfDqcfzDw4) `7XfDqcfzDw4` | `powerbi/` |
| 10 | [AAD / Key Vault](https://www.youtube.com/watch?v=3U4B8PEQsyo) `3U4B8PEQsyo` | `governance/`, `terraform/keyvault.tf`, `terraform/rbac.tf` |
| 11 | [E2E pipeline testing](https://www.youtube.com/watch?v=J9B8BqHDjw4) `J9B8BqHDjw4` | `adf/pipeline/pl_e2e_lakehouse.json`, `tests/` |
| short | [Azure DE 2025](https://www.youtube.com/watch?v=el_bU12qhUQ) `el_bU12qhUQ` | README only |

Compilation (not a substitute for the parts): [`iQ41WqhHglk`](https://www.youtube.com/watch?v=iQ41WqhHglk). Chapter detail: `notes/VIDEO.md`.

## Layout

| Path | Role |
| --- | --- |
| `sql/` | On-prem CedarTide schema, seed, ingest manifest |
| `sample_data/` | CSV stand-ins for those tables |
| `adf/` | Factory JSON: SHIR, Lookup+ForEach Copy, Databricks, Synapse |
| `notebooks/` | PySpark bronze→silver→gold (Delta) |
| `lakehouse/` | Local JSONL mock + secret scan |
| `sql/synapse/` | Serverless views over gold Delta + refresh proc |
| `powerbi/` | DAX measures against the Synapse views |
| `terraform/` | RG, ADLS, ADF, Databricks, Synapse, Key Vault, RBAC — flags off |
| `governance/` | Entra groups and Key Vault secret **names** |
| `tests/` | pytest, no cloud |

## Secrets

None are committed. Linked services resolve SQL, Databricks, and Synapse through Key Vault secret **names**. Do not paste connection strings, PATs, or `AccountKey=` values into JSON or `.tfvars`.
