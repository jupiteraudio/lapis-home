// Polar → Brevo: Lapis news opt-in from the checkout.
//
// Polar calls this Cloudflare Worker on every order (webhook events order.created and order.paid).
// When the customer ticked "Send me Lapis news" (custom field slug `lapis-news`), the Worker asks
// Brevo to send its double opt-in email; the address joins the "Lapis news" list only after the
// customer clicks the confirmation link. Nothing else is stored here, and orders without the tick
// are ignored. The getting-started email itself comes from Polar (the "Getting started with Lapis"
// benefit), so every customer gets it whatever happens here.
//
// Secrets (Cloudflare › Worker › Settings › Variables and secrets):
//   POLAR_WEBHOOK_SECRET   the secret Polar shows when you create the webhook endpoint
//   BREVO_API_KEY          a Brevo API key (Brevo › SMTP & API › API keys)
// Variables:
//   BREVO_LIST_ID          3 (the "Lapis news" list)
//   BREVO_DOI_TEMPLATE_ID  the id of the double opt-in template in Brevo
//   REDIRECT_URL           https://lapis.jupiteraudio.org/news/confirmed/

const FIELD = 'lapis-news';
const TOLERANCE_S = 300;

export default {
  async fetch(request, env) {
    if (request.method !== 'POST') return new Response('Lapis news webhook', { status: 200 });
    const body = await request.text();
    if (!(await verify(request.headers, body, env.POLAR_WEBHOOK_SECRET))) {
      return new Response('bad signature', { status: 401 });
    }
    let event;
    try { event = JSON.parse(body); } catch { return new Response('bad json', { status: 400 }); }
    const result = await handle(event, env);
    return new Response(JSON.stringify(result), { status: 200, headers: { 'content-type': 'application/json' } });
  },
};

export async function handle(event, env, fetchImpl = fetch) {
  const type = event && event.type;
  if (type !== 'order.created' && type !== 'order.paid') return { skipped: 'event ' + type };
  const order = event.data || {};
  if (type === 'order.created' && order.status !== 'paid') return { skipped: 'order not paid yet' };
  const fields = order.custom_field_data || {};
  if (fields[FIELD] !== true) return { skipped: 'no opt-in' };
  const email = (order.customer && order.customer.email) || order.customer_email;
  if (!email) return { skipped: 'no email' };

  const listId = Number(env.BREVO_LIST_ID || 3);
  const headers = { 'api-key': env.BREVO_API_KEY, 'content-type': 'application/json', accept: 'application/json' };

  // Already confirmed on the list? Then nothing to do (order.created and order.paid both arrive).
  const existing = await fetchImpl('https://api.brevo.com/v3/contacts/' + encodeURIComponent(email), { headers });
  if (existing.ok) {
    const c = await existing.json();
    if ((c.listIds || []).includes(listId)) return { skipped: 'already subscribed' };
  }

  const res = await fetchImpl('https://api.brevo.com/v3/contacts/doubleOptinConfirmation', {
    method: 'POST',
    headers,
    body: JSON.stringify({
      email,
      includeListIds: [listId],
      templateId: Number(env.BREVO_DOI_TEMPLATE_ID),
      redirectionUrl: env.REDIRECT_URL || 'https://lapis.jupiteraudio.org/news/confirmed/',
      attributes: { SOURCE: 'Polar checkout' },
    }),
  });
  if (!res.ok) {
    const text = await res.text();
    // Let Polar retry on Brevo trouble.
    throw new Error('Brevo ' + res.status + ': ' + text.slice(0, 300));
  }
  return { ok: 'double opt-in sent', order: order.id };
}

// Standard Webhooks signature, verified the way Polar's own SDK does (@polar-sh/sdk webhooks):
// HMAC-SHA256 over "id.timestamp.body"; the key is the secret's UTF-8 bytes, or its base64 decoding
// (without a "whsec_" prefix); header "v1,<base64 sig> v1,<sig2>".
export async function verify(headers, body, secret, nowS = Math.floor(Date.now() / 1000)) {
  const id = headers.get('webhook-id');
  const ts = headers.get('webhook-timestamp');
  const sigs = headers.get('webhook-signature');
  if (!id || !ts || !sigs || !secret) return false;
  const t = Number(ts);
  if (!Number.isFinite(t) || Math.abs(nowS - t) > TOLERANCE_S) return false;
  const data = new TextEncoder().encode(`${id}.${Math.floor(t)}.${body}`);
  const keys = [new TextEncoder().encode(secret)];
  const b = decodeBase64(secret.startsWith('whsec_') ? secret.slice(6) : secret);
  if (b && b.byteLength) keys.push(b);
  for (const raw of keys) {
    const key = await crypto.subtle.importKey('raw', raw, { name: 'HMAC', hash: 'SHA-256' }, false, ['verify']);
    for (const s of sigs.split(' ')) {
      const [v, sig] = s.split(',', 2);
      if (v !== 'v1' || !sig) continue;
      const bytes = decodeBase64(sig);
      if (bytes && (await crypto.subtle.verify('HMAC', key, bytes, data))) return true;
    }
  }
  return false;
}

function decodeBase64(s) {
  try {
    const bin = atob(s);
    return Uint8Array.from(bin, (c) => c.charCodeAt(0));
  } catch {
    return null;
  }
}
