output "resource_group_name" {
  value       = try(azurerm_resource_group.lakehouse[0].name, null)
  description = "Null until enable_resource_group is true."
}

output "storage_account_name" {
  value       = try(azurerm_storage_account.lake[0].name, null)
  description = "Null until enable_storage is true."
}

output "data_factory_name" {
  value = try(azurerm_data_factory.lakehouse[0].name, null)
}

output "databricks_workspace_url" {
  value = try(azurerm_databricks_workspace.lakehouse[0].workspace_url, null)
}

output "synapse_workspace_name" {
  value = try(azurerm_synapse_workspace.lakehouse[0].name, null)
}

output "key_vault_name" {
  value = try(azurerm_key_vault.lakehouse[0].name, null)
}

output "lake_filesystems" {
  value = var.enable_storage ? local.lake_containers : []
}
