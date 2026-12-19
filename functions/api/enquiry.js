const fields = {
  enquiry: ['topic', 'person', 'company', 'email', 'part', 'message'],
  request: ['mode', 'parts', 'company', 'email', 'destination']
};
export async function onRequestPost({ request, env }) {
  const reply = (ok, status, extra = {}) => Response.json({ok, ...extra}, {status, headers: {'Cache-Control':'no-store'}});
  if (request.headers.get('Origin') !== new URL(request.url).origin) return reply(false, 403);
  if (!request.headers.get('Content-Type')?.startsWith('application/json')) return reply(false, 415);
  const raw = await request.text();
  if (raw.length > 32000) return reply(false, 413);
  let data;
  try { data = JSON.parse(raw); } catch { return reply(false, 400); }
  if (!data || !Object.hasOwn(fields, data.type) || !/^[a-f0-9-]{36}$/i.test(data.id)) return reply(false, 400);
  for (const field of fields[data.type]) {
    if (typeof data[field] !== 'string' || !data[field].trim() || data[field].length > 16000) return reply(false, 400);
  }
  if (!/^[^\s@<>,;]+@[^\s@<>,;]+\.[^\s@<>,;]+$/.test(data.email) || data.email.length > 254) return reply(false, 400);
  const optional = ['quantity','needBy','targetPrice','approvedAlternate'];
  for(const key of optional) if(data[key] !== undefined && (typeof data[key] !== 'string' || data[key].length > 240)) return reply(false,400);
  if (!env.RESEND_API_KEY) return reply(false, 503);
  try {
    const response = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: {'Authorization': 'Bearer ' + env.RESEND_API_KEY, 'Content-Type':'application/json', 'Idempotency-Key':data.id},
      body: JSON.stringify({
        from: 'WiserComponents Website <enquiries@wisercomponents.com>',
        to: ['sales@wisercomponents.com'], reply_to: data.email,
        subject: data.type === 'request' ? 'Website RFQ | WiserComponents' : 'Website enquiry | WiserComponents',
        text: [...fields[data.type], ...optional].filter(key=>data[key]).map(key => key + ': ' + data[key]).join('\n\n')
      })
    });
    if (!response.ok || !(await response.json()).id) return reply(false, 502);
    return reply(true, 200, {reference: 'RFQ-' + data.id});
  } catch { return reply(false, 502); }
}
