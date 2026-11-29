/** Fetch JSON and throw a descriptive error for HTTP or parsing failures. */
export async function fetchJson(url, options = {}) {
  const response = await fetch(url, { ...options, headers: { Accept: 'application/json', ...options.headers } });
  if (!response.ok) {
    const detail = (await response.text()).slice(0, 500);
    throw new Error(`HTTP ${response.status}: ${detail}`);
  }
  if (response.status === 204) return null;
  try { return await response.json(); } catch (error) { throw new Error('Response was not valid JSON', { cause: error }); }
}
