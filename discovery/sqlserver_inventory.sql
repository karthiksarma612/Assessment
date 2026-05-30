-- SQL Server inventory script
SELECT 'tables' AS object_type, COUNT(*) AS object_count FROM sys.tables
UNION ALL
SELECT 'views', COUNT(*) FROM sys.views
UNION ALL
SELECT 'procedures', COUNT(*) FROM sys.procedures
UNION ALL
SELECT 'functions', COUNT(*) FROM sys.objects WHERE type IN ('FN', 'IF', 'TF')
UNION ALL
SELECT 'triggers', COUNT(*) FROM sys.triggers;

SELECT name AS login_name, type_desc, is_disabled FROM sys.sql_logins;

SELECT DB_NAME() AS db_name, compatibility_level FROM sys.databases WHERE name = DB_NAME();
