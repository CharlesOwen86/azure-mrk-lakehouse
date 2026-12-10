from __future__ import annotations

from pathlib import Path

FLAGS = (
    "enable_resource_group",
    "enable_storage",
    "enable_data_factory",
    "enable_databricks",
    "enable_synapse",
    "enable_key_vault",
    "enable_rbac",
)


def test_terraform_flags_default_false(project_root: Path) -> None:
    variables = (project_root / "terraform" / "variables.tf").read_text(encoding="utf-8")
    example = (project_root / "terraform" / "terraform.tfvars.example").read_text(encoding="utf-8")
    for flag in FLAGS:
        assert flag in variables
        assert f"{flag}=false" in example.replace(" ", "")
    assert "default     = false" in variables


def test_terraform_covers_playlist_services(project_root: Path) -> None:
    files = {p.name: p.read_text(encoding="utf-8") for p in (project_root / "terraform").glob("*.tf")}
    joined = "\n".join(files.values())
    assert "azurerm_storage_account" in joined
    assert "is_hns_enabled" in joined
    assert "azurerm_storage_data_lake_gen2_filesystem" in joined
    assert "azurerm_data_factory" in joined
    assert "azurerm_databricks_workspace" in joined
    assert "azurerm_synapse_workspace" in joined
    assert "azuread_authentication_only" in joined
    assert "azurerm_key_vault" in joined
    assert "sql_administrator_login_password" not in joined
    assert "AccountKey" not in joined


def test_example_tfvars_has_empty_object_ids(project_root: Path) -> None:
    example = (project_root / "terraform" / "terraform.tfvars.example").read_text(encoding="utf-8")
    assert 'engineers_object_id = ""' in example
    assert 'analysts_object_id  = ""' in example
