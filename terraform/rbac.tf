resource "azurerm_role_assignment" "engineers_blob" {
  count                = var.enable_rbac && var.enable_storage ? 1 : 0
  scope                = azurerm_storage_account.lake[0].id
  role_definition_name = "Storage Blob Data Contributor"
  principal_id         = var.engineers_object_id
}

resource "azurerm_role_assignment" "analysts_blob" {
  count                = var.enable_rbac && var.enable_storage ? 1 : 0
  scope                = azurerm_storage_account.lake[0].id
  role_definition_name = "Storage Blob Data Reader"
  principal_id         = var.analysts_object_id
}

resource "azurerm_role_assignment" "engineers_adf" {
  count                = var.enable_rbac && var.enable_data_factory ? 1 : 0
  scope                = azurerm_data_factory.lakehouse[0].id
  role_definition_name = "Data Factory Contributor"
  principal_id         = var.engineers_object_id
}

resource "azurerm_role_assignment" "engineers_kv" {
  count                = var.enable_rbac && var.enable_key_vault ? 1 : 0
  scope                = azurerm_key_vault.lakehouse[0].id
  role_definition_name = "Key Vault Secrets Officer"
  principal_id         = var.engineers_object_id
}

resource "azurerm_role_assignment" "adf_kv" {
  count                = var.enable_rbac && var.enable_key_vault && var.enable_data_factory ? 1 : 0
  scope                = azurerm_key_vault.lakehouse[0].id
  role_definition_name = "Key Vault Secrets User"
  principal_id         = azurerm_data_factory.lakehouse[0].identity[0].principal_id
}
