/** Parse JSON with an optional fallback. */
export function parseJson(value, fallback) {
  try { return JSON.parse(value); } catch (error) {
    if (arguments.length > 1) return fallback;
    throw error;
  }
}
/** Serialize JSON with readable formatting when requested. */
export function stringifyJson(value, pretty = false) { return JSON.stringify(value, null, pretty ? 2 : 0); }
