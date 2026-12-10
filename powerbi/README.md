# Power BI — Cedar & Tide gold

Playlist Part 9 connects Power BI to **Synapse serverless SQL**, not directly to bronze.

1. Get data → Azure Synapse Analytics SQL → serverless endpoint.
2. Import or DirectQuery the `gold.*` views (`sql/synapse/02_gold_views.sql`).
3. Relationships:
   - `fact_ticket_line[member_id]` → `dim_member[member_id]`
   - `fact_ticket_line[gear_sku]` → `dim_gear[gear_sku]`
   - `fact_ticket_line[depot_id]` → `dim_depot[depot_id]`
   - `fact_ticket_line[staff_id]` → `dim_staff[staff_id]`
   - `fact_ticket_line[date_key]` → `dim_date[date_key]`
4. Paste measures from `measures.dax`.
5. Suggested visuals: net sales by coast region, sell-through from `gold.gear_velocity`, tickets over `dim_date`.

Authenticate with Entra ID (the analysts group in `governance/entra-roles.md`). Do not embed SQL passwords in the `.pbix`.
