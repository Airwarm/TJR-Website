for (const comparison of document.querySelectorAll('[data-refit]')) {
    const control = comparison.querySelector('.refit-control');
    const slider = control.querySelector('input');
    function updateComparison() {
        const during = slider.valueAsNumber;
        comparison.style.setProperty('--during', during + '%');
        comparison.dataset.view = during === 0 ? 'finished' : during === 100 ? 'during' : 'comparison';
        const description = during === 0 ? 'Finished photo'
            : during === 100 ? 'Photo during the refit'
            : during + '% during the refit, ' + (100 - during) + '% finished';
        slider.setAttribute('aria-valuetext', description);
    }
    slider.addEventListener('input', updateComparison);
    updateComparison();
    comparison.dataset.ready = '';
    control.hidden = false;
}
