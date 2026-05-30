# SQL Server Migration Options

## Option 1: BACPAC (offline)
- Best for moderate database sizes and longer downtime windows.
- Target: Azure SQL Database.

## Option 2: Native backup/restore
- Best for high compatibility requirements.
- Target: Azure SQL Managed Instance.

## Option 3: Azure DMS online/offline
- Best when reducing downtime is required.
- Target: Azure SQL Database or Managed Instance.

## Option 4: Replication/CDC staged cutover
- Best for low downtime with complex coordination.
- Requires strong rollback and divergence handling.
