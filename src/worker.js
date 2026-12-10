// Замена contact.php: обработчик формы на Cloudflare Workers.
const FROM = { email: 'hello@keinstyle.dev', name: 'KeinStyle' };
const DEFAULT_TO = 'hello@keinstyle.dev';

function respond(status, success, message, headers = {}) {
  return new Response(JSON.stringify({ success, message }), {
    status,
    headers: {
      'Content-Type': 'application/json; charset=UTF-8',
      'Cache-Control': 'no-store',
      ...headers,
    },
  });
}

// Как strlen() в PHP: длина в байтах.
const bytes = (value) => new TextEncoder().encode(value).length;
const EMAIL_RE = /^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+$/;

async function handleContact(request, env) {
  if (request.method !== 'POST') {
    return respond(405, false, 'Method not allowed.', { Allow: 'POST' });
  }

  // Вместо PHP-сессии и CSRF-токена: принимаем запросы только со своего сайта.
  if (request.headers.get('Origin') !== new URL(request.url).origin) {
    return respond(403, false, 'Your session has expired. Refresh the page and try again.');
  }

  let form;
  try {
    form = await request.formData();
  } catch {
    return respond(422, false, 'Please enter a valid email address and a message.');
  }
  const field = (key) => String(form.get(key) ?? '').trim();

  // Honeypot: ботам отвечаем "успех", но письмо не отправляем.
  if (field('website') !== '') {
    return respond(200, true, 'Thanks — your message has been sent.');
  }

  const name = field('name').replace(/[\r\n]+/g, ' ');
  const email = field('email');
  const message = field('message');

  if (!EMAIL_RE.test(email) || message === '' || bytes(email) > 254 || bytes(name) > 120 || bytes(message) > 10000) {
    return respond(422, false, 'Please enter a valid email address and a message.');
  }

  try {
    await env.EMAIL.send({
      from: FROM,
      to: env.CONTACT_TO || DEFAULT_TO,
      replyTo: { email, name: name || email },
      subject: 'New project inquiry - KeinStyle',
      text: 'New message from the KeinStyle website\n\n'
        + `Name: ${name || 'Not provided'}\n`
        + `Email: ${email}\n\n`
        + `Message:\n${message}\n`,
    });
    return respond(200, true, 'Thanks — your message has been sent.');
  } catch (error) {
    console.error('KeinStyle contact form send failed:', error.code, error.message);
    return respond(500, false, 'Sorry, the message could not be sent. Please try again or email hello@keinstyle.dev.');
  }
}

export default {
  async fetch(request, env) {
    if (new URL(request.url).pathname === '/api/contact') {
      return handleContact(request, env);
    }
    return env.ASSETS.fetch(request);
  },
};
