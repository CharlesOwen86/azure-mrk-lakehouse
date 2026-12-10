# Entra ID (AAD) groups — Cedar & Tide lakehouse

Playlist Part 10 creates security groups and assigns data-plane roles. This repo
keeps **object id placeholders** only. Terraform `enable_rbac` stays false until
you paste real group ids from your tenant (never commit them in a public fork
if the tenant is private; ids are not secrets but they are tenant-specific).

| Group (create in Entra) | Purpose | Azure role |
| --- | --- | --- |
| `sg-cedartide-engineers` | ADF, Databricks, bronze/silver writes | Storage Blob Data Contributor, Data Factory Contributor, Key Vault Secrets Officer |
| `sg-cedartide-analysts` | Power BI + gold reads | Storage Blob Data Reader on the account, Synapse SQL reader |
| `sg-cedartide-ops` | Pipeline monitor | Data Factory Monitoring, Reader on the RG |

Managed identities (created with the resources, not in git):

- ADF system-assigned identity → **Key Vault Secrets User** so linked services can resolve secret *names*.
- Databricks / Synapse system-assigned identities → **Storage Blob Data Contributor** on the lake account.

Do not add users as Storage Account Key operators. Credential passthrough / ABAC is the playlist pattern; this recreation uses RBAC + Key Vault names.
