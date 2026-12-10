USE CedarTide;
GO
-- Seed matches sample_data/*.csv (without the intentional reject row L-BAD).
-- Local tests load the CSVs; this script is for a real SQL Server box.

INSERT INTO dbo.CoOpMember (MemberID, MemberName, HarborCity, CoastRegion, ContactEmail, MemberSince, IsActive) VALUES
    (N'M-1001', N'Salish Kayak Co-op', N'Port Townsend', N'Salish Sea', N'ops@salishkayak.example', '2018-03-12', 1),
    (N'M-1002', N'Rainshadow Paddles', N'Sequim', N'Salish Sea', N'hello@rainshadow.example', '2019-07-04', 1),
    (N'M-1003', N'Neah Bay Outfitters', N'Neah Bay', N'Pacific Coast', N'dock@neahbay.example', '2016-03-18', 1),
    (N'M-1004', N'Columbia Gorge Marine', N'Hood River', N'Columbia Gorge', N'gear@gorge-marine.example', '2020-11-01', 1),
    (N'M-1005', N'Tillamook Tide Co', N'Tillamook', N'Pacific Coast', N'orders@tillamooktide.example', '2017-05-22', 0),
    (N'M-1006', N'San Juan Chart Room', N'Friday Harbor', N'Salish Sea', N'charts@sanjuan.example', '2021-02-14', 1);

INSERT INTO dbo.GearCategory (CategoryID, CategoryName, ParentCategory) VALUES
    (N'C-01', N'Human-powered craft', N'Watercraft'),
    (N'C-02', N'Safety and flotation', N'Safety'),
    (N'C-03', N'Line and hardware', N'Rigging'),
    (N'C-04', N'Camp and trail', N'Shore');

INSERT INTO dbo.Supplier (SupplierID, SupplierName, OriginHarbor) VALUES
    (N'S-10', N'Fjord Fiber Works', N'Bellingham'),
    (N'S-20', N'Cape Flattery Line Co', N'Port Angeles'),
    (N'S-30', N'Cascadia Foam Lab', N'Astoria');

INSERT INTO dbo.Depot (DepotID, DepotName, HarborCity, CoastRegion) VALUES
    (N'D-01', N'Cedar Yard', N'Port Townsend', N'Salish Sea'),
    (N'D-02', N'Tide Shed', N'Astoria', N'Pacific Coast'),
    (N'D-03', N'Gorge Loft', N'Hood River', N'Columbia Gorge');

INSERT INTO dbo.Staff (StaffID, StaffName, RoleTitle, DepotID) VALUES
    (N'E-01', N'Mira Solano', N'Yard lead', N'D-01'),
    (N'E-02', N'Owen Park', N'Picker', N'D-01'),
    (N'E-03', N'Hana Voss', N'Yard lead', N'D-02'),
    (N'E-04', N'Theo Marsh', N'Picker', N'D-03');

INSERT INTO dbo.GearItem (GearSKU, GearName, CategoryID, SupplierID, ListPrice, WeightKg, IsDiscontinued) VALUES
    (N'CT-KAYAK-12', N'Cedar 12ft touring kayak', N'C-01', N'S-10', 1840.00, 19.50, 0),
    (N'CT-KAYAK-14', N'Tide 14ft expedition kayak', N'C-01', N'S-10', 2145.00, 22.00, 0),
    (N'CT-PFD-PRO', N'Salish foam PFD', N'C-02', N'S-30', 89.50, 0.90, 0),
    (N'CT-PFD-KID', N'Harbor youth PFD', N'C-02', N'S-30', 64.00, 0.55, 0),
    (N'CT-THROW-70', N'70ft throw bag', N'C-02', N'S-20', 42.00, 0.70, 0),
    (N'CT-LINE-8', N'8mm dock line (50ft)', N'C-03', N'S-20', 36.50, 1.80, 0),
    (N'CT-CLEAT-6', N'6in bronze cleat', N'C-03', N'S-20', 18.75, 0.40, 0),
    (N'CT-TENT-3', N'Spruce 3-person tent', N'C-04', N'S-10', 289.00, 3.10, 0),
    (N'CT-STOVE-1', N'Tide pocket stove', N'C-04', N'S-30', 54.00, 0.35, 1),
    (N'CT-DRY-20', N'20L dry bag', N'C-04', N'S-30', 28.00, 0.25, 0);

INSERT INTO dbo.SalesTicket (TicketID, TicketDate, MemberID, DepotID, StaffID) VALUES
    (N'T-5001', '2026-03-02', N'M-1001', N'D-01', N'E-01'),
    (N'T-5002', '2026-03-03', N'M-1002', N'D-01', N'E-02'),
    (N'T-5003', '2026-03-05', N'M-1003', N'D-02', N'E-03'),
    (N'T-5004', '2026-03-08', N'M-1004', N'D-03', N'E-04'),
    (N'T-5005', '2026-03-09', N'M-1006', N'D-01', N'E-01'),
    (N'T-5006', '2026-03-11', N'M-1001', N'D-02', N'E-03'),
    (N'T-5007', '2026-03-12', N'M-1003', N'D-02', N'E-03'),
    (N'T-5008', '2026-03-14', N'M-1004', N'D-03', N'E-04');

INSERT INTO dbo.SalesTicketLine (LineID, TicketID, GearSKU, Qty, UnitPrice, DiscountPct) VALUES
    (N'L-01', N'T-5001', N'CT-KAYAK-12', 1, 1840.00, 0),
    (N'L-02', N'T-5001', N'CT-PFD-PRO', 2, 89.50, 5),
    (N'L-03', N'T-5002', N'CT-LINE-8', 6, 36.50, 0),
    (N'L-04', N'T-5002', N'CT-CLEAT-6', 4, 18.75, 0),
    (N'L-05', N'T-5003', N'CT-THROW-70', 8, 42.00, 10),
    (N'L-06', N'T-5003', N'CT-PFD-KID', 4, 64.00, 0),
    (N'L-07', N'T-5004', N'CT-TENT-3', 2, 289.00, 0),
    (N'L-08', N'T-5004', N'CT-DRY-20', 6, 28.00, 0),
    (N'L-09', N'T-5005', N'CT-KAYAK-14', 1, 2145.00, 0),
    (N'L-10', N'T-5005', N'CT-PFD-PRO', 1, 89.50, 0),
    (N'L-11', N'T-5006', N'CT-LINE-8', 12, 36.50, 15),
    (N'L-12', N'T-5006', N'CT-CLEAT-6', 8, 18.75, 0),
    (N'L-13', N'T-5007', N'CT-STOVE-1', 3, 54.00, 0),
    (N'L-14', N'T-5008', N'CT-TENT-3', 1, 289.00, 8),
    (N'L-15', N'T-5008', N'CT-DRY-20', 4, 28.00, 0);

INSERT INTO dbo.InboundLot (LotID, SupplierID, DepotID, GearSKU, QtyReceived, ReceivedDate) VALUES
    (N'LOT-01', N'S-10', N'D-01', N'CT-KAYAK-12', 6, '2026-02-20'),
    (N'LOT-02', N'S-10', N'D-01', N'CT-KAYAK-14', 4, '2026-02-20'),
    (N'LOT-03', N'S-30', N'D-02', N'CT-PFD-PRO', 40, '2026-02-22'),
    (N'LOT-04', N'S-20', N'D-02', N'CT-LINE-8', 80, '2026-02-24'),
    (N'LOT-05', N'S-30', N'D-03', N'CT-DRY-20', 50, '2026-02-27');
GO
