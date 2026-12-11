-- Compte en lecture seule, utilisé par le serveur MCP PostgreSQL (chapitre 7).
CREATE ROLE lecture LOGIN PASSWORD 'lecture';
GRANT CONNECT ON DATABASE shop TO lecture;
GRANT USAGE ON SCHEMA public TO lecture;
ALTER DEFAULT PRIVILEGES FOR ROLE shop IN SCHEMA public GRANT SELECT ON TABLES TO lecture;
