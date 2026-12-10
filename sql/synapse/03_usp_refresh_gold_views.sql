CREATE OR ALTER PROCEDURE dbo.usp_refresh_gold_views
AS
BEGIN
    SET NOCOUNT ON;
    -- Serverless views are metadata over Delta; this proc is the ADF activity contract.
    -- Touch each view so the pipeline fails if the gold files are missing.
    SELECT TOP (1) member_id FROM gold.dim_member;
    SELECT TOP (1) gear_sku FROM gold.dim_gear;
    SELECT TOP (1) line_id FROM gold.fact_ticket_line;
    SELECT TOP (1) coast_region FROM gold.daily_sales_by_coast;
END
GO
