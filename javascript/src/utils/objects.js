/** Pick selected own properties from an object. */
export function pick(object, keys) {
  if (object === null || typeof object !== 'object' || Array.isArray(object)) throw new TypeError('object must be a plain object');
  return Object.fromEntries(keys.filter((key) => Object.hasOwn(object, key)).map((key) => [key, object[key]]));
}
/** Omit selected own properties from an object. */
export function omit(object, keys) {
  const excluded = new Set(keys);
  return Object.fromEntries(Object.entries(object).filter(([key]) => !excluded.has(key)));
}
