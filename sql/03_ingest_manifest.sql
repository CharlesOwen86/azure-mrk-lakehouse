USE CedarTide;
GO

DELETE FROM dbo.IngestManifest;

INSERT INTO dbo.IngestManifest (TableName, BronzePath, IsEnabled) VALUES
    (N'CoOpMember',      N'coop_member',      1),
    (N'GearCategory',    N'gear_category',    1),
    (N'Supplier',        N'supplier',         1),
    (N'Staff',           N'staff',            1),
    (N'Depot',           N'depot',            1),
    (N'GearItem',        N'gear_item',        1),
    (N'SalesTicket',     N'sales_ticket',     1),
    (N'SalesTicketLine', N'sales_ticket_line',1),
    (N'InboundLot',      N'inbound_lot',      1);
GO
