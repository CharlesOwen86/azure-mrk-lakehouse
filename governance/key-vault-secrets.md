# Key Vault secret names

Values never live in this repository. After `enable_key_vault=true` and apply,
create secrets with the Azure CLI from a local file (not argv):

```bash
az keyvault secret set --vault-name kv-cedartide-dev --name onprem-sql-connection-string --file ./onprem-sql.connection
```

| Secret name | Used by |
| --- | --- |
| `onprem-sql-connection-string` | ADF `ls_onprem_sql` |
| `databricks-pat` | ADF `ls_databricks` (prefer AAD passthrough when the workspace allows it) |
| `synapse-sql-connection-string` | ADF `ls_synapse` |

The factory JSON references these **names** through `AzureKeyVaultSecret`. There is
no storage account key, SQL password assignment, or PAT literal in `adf/` or `terraform/`.
