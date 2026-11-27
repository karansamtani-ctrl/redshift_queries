-- Connection test: lists the schemas you can see and how many tables each has.
SELECT table_schema, COUNT(*) AS tables
FROM information_schema.tables
WHERE table_schema NOT IN ('pg_catalog', 'information_schema')
  AND table_schema NOT LIKE 'pg_%'
GROUP BY table_schema
ORDER BY table_schema;
