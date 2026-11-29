# Cloudflare D1 example

Example schema:

```sql
CREATE TABLE IF NOT EXISTS notes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL CHECK (length(title) BETWEEN 1 AND 160),
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

Use prepared statements and never concatenate untrusted input into SQL:

```js
const result = await env.DB.prepare('INSERT INTO notes (title) VALUES (?) RETURNING id, title, created_at').bind(title).first();
```
