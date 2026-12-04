const photos = [...document.querySelectorAll('[data-project-photo]')];

if (typeof HTMLDialogElement !== 'undefined' && typeof HTMLDialogElement.prototype.showModal === 'function' && photos.length) {
    const dialog = document.createElement('dialog');
    dialog.className = 'photo-dialog';
    dialog.setAttribute('aria-labelledby', 'project-photo-caption');
    dialog.innerHTML = `
        <header><button type="button" class="photo-close">Close photo</button></header>
        <figure><img alt=""><figcaption id="project-photo-caption"></figcaption></figure>
        <div class="photo-controls">
            <button type="button" data-step="-1">Previous photo</button>
            <button type="button" data-step="1">Next photo</button>
        </div>`;
    document.body.append(dialog);

    const image = dialog.querySelector('img');
    const caption = dialog.querySelector('figcaption');
    let selected = 0;
    let previousFocus;

    function show(index) {
        selected = (index + photos.length) % photos.length;
        const photo = photos[selected];
        image.src = photo.href;
        image.alt = photo.querySelector('img').alt;
        caption.textContent = image.alt;
    }

    photos.forEach((photo, index) => photo.addEventListener('click', event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        previousFocus = photo;
        show(index);
        dialog.showModal();
    }));
    dialog.querySelector('.photo-close').addEventListener('click', () => dialog.close());
    dialog.querySelectorAll('[data-step]').forEach(button => {
        button.addEventListener('click', () => show(selected + Number(button.dataset.step)));
        button.hidden = photos.length < 2;
    });
    dialog.addEventListener('keydown', event => {
        if (event.key === 'ArrowLeft') show(selected - 1);
        if (event.key === 'ArrowRight') show(selected + 1);
    });
    dialog.addEventListener('close', () => previousFocus?.focus());
}
