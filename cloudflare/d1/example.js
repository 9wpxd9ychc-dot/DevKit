/** D1 usage example. Bind DB in wrangler.toml as `DB`. */
export async function listNotes(db) {
  const { results } = await db.prepare('SELECT id, title, created_at FROM notes ORDER BY created_at DESC LIMIT ?').bind(50).all();
  return results;
}

export async function createNote(db, id, title) {
  if (typeof id !== 'string' || !id.trim() || typeof title !== 'string' || !title.trim() || title.length > 200) {
    throw new TypeError('Invalid note');
  }
  await db.prepare('INSERT INTO notes (id, title) VALUES (?, ?)').bind(id, title.trim()).run();
}
