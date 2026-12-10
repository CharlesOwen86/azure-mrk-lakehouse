resource "random_string" "st" {
  count   = var.enable_storage ? 1 : 0
  length  = 6
  upper   = false
  special = false
}

resource "azurerm_storage_account" "lake" {
  count                            = var.enable_storage ? 1 : 0
  name                             = "st${local.name_prefix}${random_string.st[0].result}"
  resource_group_name              = azurerm_resource_group.lakehouse[0].name
  location                         = azurerm_resource_group.lakehouse[0].location
  account_tier                     = "Standard"
  account_replication_type         = "LRS"
  account_kind                     = "StorageV2"
  is_hns_enabled                   = true
  min_tls_version                  = "TLS1_2"
  allow_nested_items_to_be_public  = false
  tags                             = local.common_tags
}

resource "azurerm_storage_data_lake_gen2_filesystem" "lake" {
  for_each           = var.enable_storage ? toset(local.lake_containers) : []
  name               = each.value
  storage_account_id = azurerm_storage_account.lake[0].id
}
