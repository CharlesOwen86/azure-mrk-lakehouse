-- Original Cedar & Tide Outfitters catalog (on-prem SQL Server).
-- Not AdventureWorks / SalesLT. Safe to run in a local Developer edition.
IF DB_ID(N'CedarTide') IS NULL
BEGIN
    CREATE DATABASE CedarTide;
END
GO
USE CedarTide;
GO
