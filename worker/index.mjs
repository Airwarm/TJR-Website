const services = [
    'Full bathroom renovation', 'Wetroom', 'Bathroom tiling', 'Other bathroom project',
];

function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, character => ({
        '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
    })[character]);
}

function html(title, body, status = 200) {
    return new Response(`<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>${title} | TJR Plumbing &amp; Tiling</title>
<link rel="stylesheet" href="/assets/style.css"></head>
<body><main class="wrap section"><h1>${title}</h1>${body}</main></body></html>`, {
        status,
        headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' },
    });
}

function submissionResult(request, status, message) {
    const sent = status === 200;
    if (request.headers.get('Accept')?.includes('application/json')) {
        return Response.json({ sent, message }, { status, headers: { 'Cache-Control': 'no-store' } });
    }
    return html(sent ? 'Enquiry sent' : 'Enquiry could not be sent', `
<p>${escapeHtml(message)}</p>
<p><a href="/contact">Back to contact</a> · <a href="tel:+447971599511">Call 07971 599511</a></p>`, status);
}

async function submit(request, database, url) {
    if (request.headers.get('Origin') !== url.origin) {
        return submissionResult(request, 403, 'Please open the contact page and try again.');
    }
    if (!request.headers.get('Content-Type')?.startsWith('application/x-www-form-urlencoded')) {
        return submissionResult(request, 415, 'Please submit your details using the contact form.');
    }

    const reader = request.body?.getReader();
    const decoder = new TextDecoder();
    let encoded = '';
    let size = 0;
    if (reader) {
        for (;;) {
            const { done, value } = await reader.read();
            if (done) break;
            size += value.byteLength;
            if (size > 16000) {
                await reader.cancel();
                return submissionResult(request, 413, 'Please shorten your message and try again.');
            }
            encoded += decoder.decode(value, { stream: true });
        }
        encoded += decoder.decode();
    }
    const fields = new URLSearchParams(encoded);
    const field = name => (fields.get(name) ?? '').trim();
    const name = field('name');
    const email = field('email');
    const phone = field('phone');
    const postcode = field('postcode').toUpperCase();
    const service = field('service');
    const details = field('details');
    const success = 'Thanks. Your enquiry has been sent to TJR.';

    if (field('website')) return submissionResult(request, 200, success);
    if (!name || name.length > 100 || email.length > 254 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)
        || (phone && !/^[+0-9(). -]{5,30}$/.test(phone)) || !/^[A-Z0-9][A-Z0-9 ]{2,11}$/.test(postcode)
        || !services.includes(service) || !details || details.length > 1500) {
        return submissionResult(request, 422, 'Please check your contact and project details, then try again.');
    }

    try {
        await database.prepare(
            'INSERT INTO enquiries (id, name, email, phone, postcode, service, details) VALUES (?, ?, ?, ?, ?, ?, ?)',
        ).bind(crypto.randomUUID(), name, email, phone, postcode, service, details).run();
        return submissionResult(request, 200, success);
    } catch {
        return submissionResult(request, 503, 'We couldn’t send your enquiry just now. Please try again or give us a call.');
    }
}

async function inbox(request, database, url, configuredOwnerEmail) {
    const ownerEmail = configuredOwnerEmail?.trim().toLowerCase();
    if (!ownerEmail) return new Response('Not found', { status: 404, headers: { 'Cache-Control': 'no-store' } });
    const signedInId = request.headers.get('oai-authenticated-user-id');
    const email = request.headers.get('oai-authenticated-user-email')?.toLowerCase();
    if (!signedInId) return Response.redirect(new URL('/signin-with-chatgpt?returnTo=%2Fenquiries', url));
    if (email !== ownerEmail && email !== ownerEmail.replace('@googlemail.com', '@gmail.com')) {
        return new Response('Not found', { status: 404, headers: { 'Cache-Control': 'no-store' } });
    }

    const page = Math.min(10000, Math.max(1, Number.parseInt(url.searchParams.get('page'), 10) || 1));
    const pageSize = 25;
    const { results } = await database.prepare(
        'SELECT received_at, name, email, phone, postcode, service, details FROM enquiries ORDER BY received_at DESC, id DESC LIMIT ? OFFSET ?',
    ).bind(pageSize + 1, (page - 1) * pageSize).all();
    const enquiries = results.slice(0, pageSize).map(row => `
<article><h2>${escapeHtml(row.service)} · ${escapeHtml(row.postcode)}</h2>
<p>${escapeHtml(row.received_at)} UTC</p>
<p><strong>${escapeHtml(row.name)}</strong> · <a href="mailto:${escapeHtml(row.email)}">${escapeHtml(row.email)}</a>
${row.phone ? ` · ${escapeHtml(row.phone)}` : ''}</p>
<p style="white-space:pre-wrap;overflow-wrap:anywhere">${escapeHtml(row.details)}</p></article>`).join('<hr>');
    const previous = page > 1 ? `<a href="?page=${page - 1}">Previous</a>` : '';
    const next = results.length > pageSize ? `<a href="?page=${page + 1}">Next</a>` : '';
    return html('TJR enquiries', `<p><a href="/contact">View contact page</a></p>
${enquiries || '<p>No enquiries on this page.</p>'}
<nav aria-label="Enquiry pages">${previous} ${next}</nav>`);
}

export default {
    async fetch(request, env) {
        const url = new URL(request.url);
        if (url.pathname === '/api/enquiry') {
            return request.method === 'POST'
                ? submit(request, env.DB, url)
                : new Response('Method not allowed', { status: 405, headers: { Allow: 'POST' } });
        }
        if (url.pathname === '/enquiries' || url.pathname === '/enquiries/') {
            return inbox(request, env.DB, url, env.TJR_INBOX_OWNER_EMAIL);
        }
        return env.ASSETS.fetch(request);
    },
};
