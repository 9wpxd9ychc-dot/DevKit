-- Example schema. Apply with: wrangler d1 execute <DB_NAME> --file=cloudflare/d1/schema.sql
CREATE TABLE IF NOT EXISTS notes (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL CHECK (length(title) <= 200),
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
