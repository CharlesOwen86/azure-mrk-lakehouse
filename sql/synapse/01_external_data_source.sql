-- Synapse serverless SQL pool (Part 8).
-- Replace the storage account name after terraform apply. No keys — managed identity.
IF NOT EXISTS (SELECT 1 FROM sys.database_scoped_credentials WHERE name = N'SynapseIdentity')
BEGIN
    CREATE DATABASE SCOPED CREDENTIAL SynapseIdentity
    WITH IDENTITY = N'Managed Identity';
END
GO

IF NOT EXISTS (SELECT 1 FROM sys.external_data_sources WHERE name = N'GoldLake')
BEGIN
    CREATE EXTERNAL DATA SOURCE GoldLake
    WITH (
        LOCATION   = N'https://stcedartidePLACEHOLDER.dfs.core.windows.net/gold',
        CREDENTIAL = SynapseIdentity
    );
END
GO

IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = N'gold')
    EXEC(N'CREATE SCHEMA gold');
GO
