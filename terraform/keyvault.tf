data "azurerm_client_config" "current" {}

resource "azurerm_key_vault" "lakehouse" {
  count                       = var.enable_key_vault ? 1 : 0
  name                        = "kv-${var.project_name}-${var.environment}"
  location                    = azurerm_resource_group.lakehouse[0].location
  resource_group_name         = azurerm_resource_group.lakehouse[0].name
  tenant_id                   = data.azurerm_client_config.current.tenant_id
  sku_name                    = "standard"
  purge_protection_enabled    = false
  soft_delete_retention_days  = 7
  enable_rbac_authorization   = true
  tags                        = local.common_tags
}

# Secret *values* are never declared here. After apply, set them with:
#   az keyvault secret set --vault-name <name> --name onprem-sql-connection-string --file <local>
# Names are documented in governance/key-vault-secrets.md
