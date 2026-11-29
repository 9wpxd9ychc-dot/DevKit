/** Retry an async operation with exponential backoff. */
export async function retry(operation, { attempts = 3, delayMs = 200, backoff = 2, shouldRetry = () => true } = {}) {
  if (typeof operation !== 'function') throw new TypeError('operation must be a function');
  if (!Number.isInteger(attempts) || attempts < 1 || delayMs < 0 || backoff < 1) throw new RangeError('Invalid retry configuration');
  let wait = delayMs;
  for (let index = 0; index < attempts; index += 1) {
    try { return await operation(); } catch (error) {
      if (index === attempts - 1 || !shouldRetry(error)) throw error;
      await new Promise((resolve) => setTimeout(resolve, wait));
      wait *= backoff;
    }
  }
}
