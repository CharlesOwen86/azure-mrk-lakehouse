resource "azurerm_data_factory" "lakehouse" {
  count                           = var.enable_data_factory ? 1 : 0
  name                            = "adf-${var.project_name}-${var.environment}"
  location                        = azurerm_resource_group.lakehouse[0].location
  resource_group_name             = azurerm_resource_group.lakehouse[0].name
  managed_virtual_network_enabled = false
  identity {
    type = "SystemAssigned"
  }
  tags = local.common_tags
}

resource "azurerm_data_factory_integration_runtime_self_hosted" "onprem" {
  count           = var.enable_data_factory ? 1 : 0
  name            = "ir-selfhosted"
  data_factory_id = azurerm_data_factory.lakehouse[0].id
}
