const form = document.querySelector('#enquiry');
const status = document.querySelector('#enquiry-status');
const button = form.querySelector('button[type="submit"]');

form.addEventListener('submit', async (event) => {
    event.preventDefault();
    button.disabled = true;
    status.dataset.state = 'pending';
    status.textContent = 'Sending your enquiry…';

    try {
        const body = new URLSearchParams(new FormData(form));
        const response = await fetch(form.action, { method: 'POST', headers: { Accept: 'application/json' }, body });
        const data = await response.json();
        if (response.ok && data.sent === true) {
            form.reset();
            status.dataset.state = 'success';
            status.textContent = 'Thanks. Your enquiry has been sent to TJR.';
        } else {
            status.dataset.state = 'error';
            status.textContent = data.message || 'We couldn’t send your enquiry. Please try again or give us a call.';
        }
    } catch {
        status.dataset.state = 'error';
        status.textContent = 'We couldn’t confirm that your enquiry was sent. Please give us a call if the problem continues.';
    } finally {
        button.disabled = false;
    }
});
