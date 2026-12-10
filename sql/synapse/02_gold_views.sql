-- Serverless views over gold Delta. ADF calls usp_refresh_gold_views after the Databricks job.
CREATE OR ALTER VIEW gold.dim_member AS
SELECT *
FROM OPENROWSET(BULK 'dim_member', DATA_SOURCE = 'GoldLake', FORMAT = 'DELTA') AS rows;
GO

CREATE OR ALTER VIEW gold.dim_gear AS
SELECT *
FROM OPENROWSET(BULK 'dim_gear', DATA_SOURCE = 'GoldLake', FORMAT = 'DELTA') AS rows;
GO

CREATE OR ALTER VIEW gold.dim_depot AS
SELECT *
FROM OPENROWSET(BULK 'dim_depot', DATA_SOURCE = 'GoldLake', FORMAT = 'DELTA') AS rows;
GO

CREATE OR ALTER VIEW gold.dim_staff AS
SELECT *
FROM OPENROWSET(BULK 'dim_staff', DATA_SOURCE = 'GoldLake', FORMAT = 'DELTA') AS rows;
GO

CREATE OR ALTER VIEW gold.dim_date AS
SELECT *
FROM OPENROWSET(BULK 'dim_date', DATA_SOURCE = 'GoldLake', FORMAT = 'DELTA') AS rows;
GO

CREATE OR ALTER VIEW gold.fact_ticket_line AS
SELECT *
FROM OPENROWSET(BULK 'fact_ticket_line', DATA_SOURCE = 'GoldLake', FORMAT = 'DELTA') AS rows;
GO

CREATE OR ALTER VIEW gold.daily_sales_by_coast AS
SELECT *
FROM OPENROWSET(BULK 'gold_daily_sales_by_coast', DATA_SOURCE = 'GoldLake', FORMAT = 'DELTA') AS rows;
GO

CREATE OR ALTER VIEW gold.gear_velocity AS
SELECT *
FROM OPENROWSET(BULK 'gold_gear_velocity', DATA_SOURCE = 'GoldLake', FORMAT = 'DELTA') AS rows;
GO
