/** Minimal Telegram webhook handler for a Cloudflare Worker. */
export default {
  async fetch(request, env) {
    if (request.method !== 'POST') return new Response('Method not allowed', { status: 405 });
    if (env.WEBHOOK_SECRET && request.headers.get('X-Telegram-Bot-Api-Secret-Token') !== env.WEBHOOK_SECRET) return new Response('Forbidden', { status: 403 });
    let update;
    try { update = await request.json(); } catch { return Response.json({ error: 'Invalid JSON' }, { status: 400 }); }
    const message = update.message;
    if (message?.text === '/start' && message.chat?.id) {
      const response = await fetch(`https://api.telegram.org/bot${env.BOT_TOKEN}/sendMessage`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ chat_id: message.chat.id, text: 'Hello! The bot is online.' }),
      });
      if (!response.ok) return Response.json({ error: 'Telegram API request failed' }, { status: 502 });
    }
    return new Response('ok');
  },
};
