# Playlist coverage

Playlist: [End to End Azure Data Engineering Real Time Project](https://www.youtube.com/playlist?list=PLrG_BXEk3kXx6KE4nBmhf6QwSHMbznP2W)

Channel: [Mr. K Talks Tech](https://www.youtube.com/@mr.ktalkstech). Feed fetched 2026-12-09 (America/New_York).

This repo follows the **public playlist architecture** with an original source domain (Cedar & Tide Outfitters). It does not reproduce Udemy lecture files, click-paths, or paid assets.

| Part | Title | YouTube id | What this repo ships |
| --- | --- | --- | --- |
| 1 | Project Overview | `mECDWTYiKp4` | README mermaid: SQL → ADF → ADLS medallion → Databricks → Synapse → Power BI + Entra + Key Vault |
| 2 | Environment Setup | `1syHqGGTkIo` | `terraform/` resource group, ADLS, ADF, Databricks, Synapse, Key Vault (all `enable_*` default false) |
| 3 | Data Ingestion (1) | `vJhEUajQsE8` | Self-hosted IR + Key Vault-backed SQL linked service + parquet bronze sink |
| 4 | Data Ingestion (2) | `i9rRASHXp0c` | Lookup `dbo.IngestManifest` + ForEach Copy of every enabled table |
| 5 | Transformation (1) Mount | `ntPEok2PZeI` | `notebooks/00_paths.py` abfss paths; optional credential-passthrough mount kept as comments |
| 6 | Transformation (2) | `OsIhBazfLKE` | Bronze→silver: snake_case, date parse, trim, typed flags, Delta/JSONL |
| 7 | Transformation (3) | `pey5GD-hWu0` | Silver→gold star + ADF Databricks activities |
| 8 | Data Loading Synapse | `FFS04NzZbm0` | Serverless `OPENROWSET` views + `usp_refresh_gold_views` |
| 9 | Reporting Power BI | `7XfDqcfzDw4` | DAX measures over gold views |
| 10 | Security and Governance (AAD) | `3U4B8PEQsyo` | Entra groups, ADLS/ADF/Synapse RBAC, Key Vault secret names |
| 11 | END to END Pipeline Testing | `J9B8BqHDjw4` | `pl_e2e_lakehouse` + pytest local run + GHA |
| 12 | How to become an Azure Data Engineer (short) | `el_bU12qhUQ` | Out of scope (career short) |

Related compilation (chapters match the parts): [`iQ41WqhHglk`](https://www.youtube.com/watch?v=iQ41WqhHglk) (0:00 overview, 11:02 env, 19:40 ingest 1, 41:31 ingest 2, 1:01:42 transform 1, 1:16:22 transform 2, 1:36:26 transform 3, then Synapse / Power BI / AAD / e2e).
