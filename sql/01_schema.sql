USE CedarTide;
GO

IF OBJECT_ID(N'dbo.SalesTicketLine', N'U') IS NOT NULL DROP TABLE dbo.SalesTicketLine;
IF OBJECT_ID(N'dbo.SalesTicket', N'U') IS NOT NULL DROP TABLE dbo.SalesTicket;
IF OBJECT_ID(N'dbo.InboundLot', N'U') IS NOT NULL DROP TABLE dbo.InboundLot;
IF OBJECT_ID(N'dbo.GearItem', N'U') IS NOT NULL DROP TABLE dbo.GearItem;
IF OBJECT_ID(N'dbo.GearCategory', N'U') IS NOT NULL DROP TABLE dbo.GearCategory;
IF OBJECT_ID(N'dbo.CoOpMember', N'U') IS NOT NULL DROP TABLE dbo.CoOpMember;
IF OBJECT_ID(N'dbo.Depot', N'U') IS NOT NULL DROP TABLE dbo.Depot;
IF OBJECT_ID(N'dbo.Staff', N'U') IS NOT NULL DROP TABLE dbo.Staff;
IF OBJECT_ID(N'dbo.Supplier', N'U') IS NOT NULL DROP TABLE dbo.Supplier;
IF OBJECT_ID(N'dbo.IngestManifest', N'U') IS NOT NULL DROP TABLE dbo.IngestManifest;
GO

CREATE TABLE dbo.CoOpMember (
    MemberID       NVARCHAR(16)  NOT NULL PRIMARY KEY,
    MemberName     NVARCHAR(120) NOT NULL,
    HarborCity     NVARCHAR(80)  NOT NULL,
    CoastRegion    NVARCHAR(40)  NOT NULL,
    ContactEmail   NVARCHAR(160) NULL,
    MemberSince    DATE          NOT NULL,
    IsActive       BIT           NOT NULL CONSTRAINT DF_CoOpMember_IsActive DEFAULT (1)
);

CREATE TABLE dbo.GearCategory (
    CategoryID     NVARCHAR(16)  NOT NULL PRIMARY KEY,
    CategoryName   NVARCHAR(80)  NOT NULL,
    ParentCategory NVARCHAR(80)  NULL
);

CREATE TABLE dbo.Supplier (
    SupplierID     NVARCHAR(16)  NOT NULL PRIMARY KEY,
    SupplierName   NVARCHAR(120) NOT NULL,
    OriginHarbor   NVARCHAR(80)  NOT NULL
);

CREATE TABLE dbo.Staff (
    StaffID        NVARCHAR(16)  NOT NULL PRIMARY KEY,
    StaffName      NVARCHAR(120) NOT NULL,
    RoleTitle      NVARCHAR(80)  NOT NULL,
    DepotID        NVARCHAR(16)  NOT NULL
);

CREATE TABLE dbo.Depot (
    DepotID        NVARCHAR(16)  NOT NULL PRIMARY KEY,
    DepotName      NVARCHAR(80)  NOT NULL,
    HarborCity     NVARCHAR(80)  NOT NULL,
    CoastRegion    NVARCHAR(40)  NOT NULL
);

CREATE TABLE dbo.GearItem (
    GearSKU          NVARCHAR(24)   NOT NULL PRIMARY KEY,
    GearName         NVARCHAR(160)  NOT NULL,
    CategoryID       NVARCHAR(16)   NOT NULL,
    SupplierID       NVARCHAR(16)   NOT NULL,
    ListPrice        DECIMAL(10, 2) NOT NULL,
    WeightKg         DECIMAL(8, 2)  NOT NULL,
    IsDiscontinued   BIT            NOT NULL CONSTRAINT DF_GearItem_IsDiscontinued DEFAULT (0),
    CONSTRAINT FK_GearItem_Category FOREIGN KEY (CategoryID) REFERENCES dbo.GearCategory (CategoryID),
    CONSTRAINT FK_GearItem_Supplier FOREIGN KEY (SupplierID) REFERENCES dbo.Supplier (SupplierID)
);

CREATE TABLE dbo.SalesTicket (
    TicketID     NVARCHAR(16) NOT NULL PRIMARY KEY,
    TicketDate   DATE         NOT NULL,
    MemberID     NVARCHAR(16) NOT NULL,
    DepotID      NVARCHAR(16) NOT NULL,
    StaffID      NVARCHAR(16) NOT NULL,
    CONSTRAINT FK_SalesTicket_Member FOREIGN KEY (MemberID) REFERENCES dbo.CoOpMember (MemberID),
    CONSTRAINT FK_SalesTicket_Depot FOREIGN KEY (DepotID) REFERENCES dbo.Depot (DepotID),
    CONSTRAINT FK_SalesTicket_Staff FOREIGN KEY (StaffID) REFERENCES dbo.Staff (StaffID)
);

CREATE TABLE dbo.SalesTicketLine (
    LineID       NVARCHAR(16)   NOT NULL PRIMARY KEY,
    TicketID     NVARCHAR(16)   NOT NULL,
    GearSKU      NVARCHAR(24)   NOT NULL,
    Qty          INT            NOT NULL,
    UnitPrice    DECIMAL(10, 2) NOT NULL,
    DiscountPct  DECIMAL(5, 2)  NOT NULL CONSTRAINT DF_SalesTicketLine_DiscountPct DEFAULT (0),
    CONSTRAINT FK_SalesTicketLine_Ticket FOREIGN KEY (TicketID) REFERENCES dbo.SalesTicket (TicketID),
    CONSTRAINT FK_SalesTicketLine_Gear FOREIGN KEY (GearSKU) REFERENCES dbo.GearItem (GearSKU)
);

CREATE TABLE dbo.InboundLot (
    LotID        NVARCHAR(16)   NOT NULL PRIMARY KEY,
    SupplierID   NVARCHAR(16)   NOT NULL,
    DepotID      NVARCHAR(16)   NOT NULL,
    GearSKU      NVARCHAR(24)   NOT NULL,
    QtyReceived  INT            NOT NULL,
    ReceivedDate DATE           NOT NULL,
    CONSTRAINT FK_InboundLot_Supplier FOREIGN KEY (SupplierID) REFERENCES dbo.Supplier (SupplierID),
    CONSTRAINT FK_InboundLot_Depot FOREIGN KEY (DepotID) REFERENCES dbo.Depot (DepotID),
    CONSTRAINT FK_InboundLot_Gear FOREIGN KEY (GearSKU) REFERENCES dbo.GearItem (GearSKU)
);

-- ADF Lookup reads this list (Part 4 pattern) instead of hard-coding table names in the pipeline.
CREATE TABLE dbo.IngestManifest (
    TableName  NVARCHAR(128) NOT NULL PRIMARY KEY,
    BronzePath NVARCHAR(128) NOT NULL,
    IsEnabled  BIT           NOT NULL CONSTRAINT DF_IngestManifest_IsEnabled DEFAULT (1)
);
GO
