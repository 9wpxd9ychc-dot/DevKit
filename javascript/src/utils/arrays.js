/** Split an array into chunks of a positive integer size. */
export function chunk(items, size) {
  if (!Array.isArray(items)) throw new TypeError('items must be an array');
  if (!Number.isInteger(size) || size < 1) throw new RangeError('size must be a positive integer');
  const result = [];
  for (let index = 0; index < items.length; index += size) result.push(items.slice(index, index + size));
  return result;
}
/** Return unique values while preserving first-seen order. */
export function unique(items) { return [...new Set(items)]; }
