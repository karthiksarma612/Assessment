-- MySQL inventory script
SELECT table_schema, COUNT(*) AS table_count
FROM information_schema.tables
WHERE table_type = 'BASE TABLE'
GROUP BY table_schema;

SELECT routine_schema, routine_type, COUNT(*) AS routine_count
FROM information_schema.routines
GROUP BY routine_schema, routine_type;

SELECT trigger_schema, COUNT(*) AS trigger_count
FROM information_schema.triggers
GROUP BY trigger_schema;

SELECT user, host FROM mysql.user;
