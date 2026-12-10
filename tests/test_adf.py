from __future__ import annotations

import json
from pathlib import Path


def _load(root: Path, rel: str) -> dict:
    return json.loads((root / rel).read_text(encoding="utf-8"))


def test_ingest_pipeline_is_lookup_foreach_copy(project_root: Path) -> None:
    pipe = _load(project_root, "adf/pipeline/pl_ingest_onprem_to_bronze.json")
    types = {act["name"]: act["type"] for act in pipe["properties"]["activities"]}
    assert types["LookupIngestManifest"] == "Lookup"
    assert types["ForEachTable"] == "ForEach"
    foreach = next(a for a in pipe["properties"]["activities"] if a["name"] == "ForEachTable")
    inner = foreach["typeProperties"]["activities"]
    assert inner[0]["type"] == "Copy"
    assert inner[0]["typeProperties"]["sink"]["type"] == "ParquetSink"


def test_e2e_pipeline_chains_ingest_transform_load(project_root: Path) -> None:
    pipe = _load(project_root, "adf/pipeline/pl_e2e_lakehouse.json")
    refs = [
        act["typeProperties"]["pipeline"]["referenceName"]
        for act in pipe["properties"]["activities"]
        if act["type"] == "ExecutePipeline"
    ]
    assert refs == ["pl_ingest_onprem_to_bronze", "pl_transform_databricks", "pl_load_synapse"]


def test_linked_services_use_key_vault_secret_names(project_root: Path) -> None:
    sql = _load(project_root, "adf/linkedService/ls_onprem_sql.json")
    dbx = _load(project_root, "adf/linkedService/ls_databricks.json")
    syn = _load(project_root, "adf/linkedService/ls_synapse.json")
    ir = sql["properties"]["connectVia"]["referenceName"]
    assert ir == "ir_selfhosted"
    assert sql["properties"]["typeProperties"]["connectionString"]["secretName"] == "onprem-sql-connection-string"
    assert dbx["properties"]["typeProperties"]["accessToken"]["secretName"] == "databricks-pat"
    assert syn["properties"]["typeProperties"]["connectionString"]["secretName"] == "synapse-sql-connection-string"
    dumped = json.dumps(sql) + json.dumps(dbx) + json.dumps(syn)
    assert "AccountKey=" not in dumped
    assert "Password=" not in dumped


def test_self_hosted_ir_present(project_root: Path) -> None:
    ir = _load(project_root, "adf/integrationRuntime/ir_selfhosted.json")
    assert ir["properties"]["type"] == "SelfHosted"
