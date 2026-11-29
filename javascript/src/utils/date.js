/** Return an ISO timestamp for the current instant. */
export function nowIso() { return new Date().toISOString(); }
/** Parse a date and reject invalid values. */
export function parseDate(value) {
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) throw new RangeError('Invalid date');
  return date;
}
