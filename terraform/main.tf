locals {
  name_prefix = "${var.project_name}${var.environment}"
  common_tags = merge(
    {
      Project     = var.project_name
      Environment = var.environment
      ManagedBy   = "terraform"
      Playlist    = "mrk-talks-tech-azure-lakehouse"
      Domain      = "cedar-tide-outfitters"
    },
    var.tags
  )
  lake_containers = ["bronze", "silver", "gold", "meta"]
}

resource "terraform_data" "platform_guard" {
  count = (
    var.enable_storage || var.enable_data_factory || var.enable_databricks ||
    var.enable_synapse || var.enable_key_vault
  ) ? 1 : 0

  lifecycle {
    precondition {
      condition     = var.enable_resource_group
      error_message = "Azure resources need enable_resource_group."
    }
  }
}

resource "terraform_data" "synapse_guard" {
  count = var.enable_synapse ? 1 : 0

  lifecycle {
    precondition {
      condition     = var.enable_storage && var.enable_resource_group
      error_message = "enable_synapse needs enable_resource_group and enable_storage."
    }
  }
}

resource "terraform_data" "rbac_guard" {
  count = var.enable_rbac ? 1 : 0

  lifecycle {
    precondition {
      condition     = var.engineers_object_id != "" && var.analysts_object_id != ""
      error_message = "enable_rbac needs engineers_object_id and analysts_object_id."
    }
  }
}

resource "azurerm_resource_group" "lakehouse" {
  count    = var.enable_resource_group ? 1 : 0
  name     = "rg-${var.project_name}-${var.environment}"
  location = var.location
  tags     = local.common_tags
}
