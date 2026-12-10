resource "azurerm_databricks_workspace" "lakehouse" {
  count                         = var.enable_databricks ? 1 : 0
  name                          = "dbw-${var.project_name}-${var.environment}"
  resource_group_name           = azurerm_resource_group.lakehouse[0].name
  location                      = azurerm_resource_group.lakehouse[0].location
  sku                           = "standard"
  managed_resource_group_name   = "rg-${var.project_name}-${var.environment}-dbw"
  public_network_access_enabled = true
  tags                          = local.common_tags
}
