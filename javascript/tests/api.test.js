import test from 'node:test';
import assert from 'node:assert/strict';
import { fetchJson } from '../src/api/fetch-json.js';

test('fetchJson parses successful JSON responses', async () => {
  const result = await fetchJson('https://example.invalid', { fetchImpl: async () => new Response('{"ok":true}', { status: 200 }) });
  assert.deepEqual(result, { ok: true });
});

test('fetchJson throws on unsuccessful responses', async () => {
  await assert.rejects(() => fetchJson('https://example.invalid', { fetchImpl: async () => new Response('no', { status: 503 }) }), /503/);
});
