resource "azurerm_synapse_workspace" "lakehouse" {
  count                                = var.enable_synapse ? 1 : 0
  name                                 = "syn-${var.project_name}-${var.environment}"
  resource_group_name                  = azurerm_resource_group.lakehouse[0].name
  location                             = azurerm_resource_group.lakehouse[0].location
  storage_data_lake_gen2_filesystem_id = azurerm_storage_data_lake_gen2_filesystem.lake["meta"].id
  azuread_authentication_only          = true
  identity {
    type = "SystemAssigned"
  }
  tags = local.common_tags
}
