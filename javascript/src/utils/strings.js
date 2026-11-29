/** Normalize whitespace and trim a string. */
export function normalizeWhitespace(value) {
  if (typeof value !== 'string') throw new TypeError('value must be a string');
  return value.trim().replace(/\s+/g, ' ');
}
/** Convert a string to a URL-friendly slug. */
export function slugify(value) {
  return normalizeWhitespace(value).normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
}
