import test from 'node:test';
import assert from 'node:assert/strict';
import { chunk, normalizeWhitespace, omit, parseDate, parseJson, pick, slugify, unique, retry } from '../src/index.js';

test('string helpers normalize whitespace and create slugs', () => {
  assert.equal(normalizeWhitespace('  hello   world '), 'hello world');
  assert.equal(slugify('Hello World!'), 'hello-world');
});
test('object helpers pick and omit keys', () => {
  assert.deepEqual(pick({ a: 1, b: 2 }, ['b']), { b: 2 });
  assert.deepEqual(omit({ a: 1, b: 2 }, ['a']), { b: 2 });
});
test('array helpers chunk and deduplicate', () => {
  assert.deepEqual(chunk([1, 2, 3], 2), [[1, 2], [3]]);
  assert.deepEqual(unique([1, 1, 2]), [1, 2]);
});
test('date and JSON helpers parse valid values and fallbacks', () => {
  assert.equal(parseDate('2026-01-01').getFullYear(), 2026);
  assert.deepEqual(parseJson('{"ok":true}'), { ok: true });
  assert.deepEqual(parseJson('{', {}), {});
});
test('async retry retries transient rejection', async () => {
  let calls = 0;
  const value = await retry(async () => { calls += 1; if (calls === 1) throw new Error('temporary'); return 'ok'; }, { attempts: 2, delayMs: 0 });
  assert.equal(value, 'ok');
  assert.equal(calls, 2);
});
