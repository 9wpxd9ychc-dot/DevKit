/** Minimal Cloudflare Worker with explicit method and error handling. */
export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (request.method === 'GET' && url.pathname === '/health') return Response.json({ ok: true, service: 'devkit-worker' });
    if (request.method === 'GET' && url.pathname === '/') return Response.json({ name: 'DevKit Worker', version: '0.1.0' });
    return Response.json({ error: 'Not found' }, { status: 404 });
  },
};
