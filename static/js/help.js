document.addEventListener('DOMContentLoaded', function () {
    const openButton = document.getElementById('openHelp');
    const closeButton = document.getElementById('closeHelp');
    const overlay = document.getElementById('helpOverlay');

    if (!openButton || !closeButton || !overlay) return;

    function openHelp() {
        overlay.classList.add('is-open');
        overlay.setAttribute('aria-hidden', 'false');
        document.body.classList.add('help-open');
        closeButton.focus();
    }

    function closeHelp() {
        overlay.classList.remove('is-open');
        overlay.setAttribute('aria-hidden', 'true');
        document.body.classList.remove('help-open');
        openButton.focus();
    }

    openButton.addEventListener('click', openHelp);
    closeButton.addEventListener('click', closeHelp);

    overlay.addEventListener('click', function (event) {
        if (event.target === overlay) closeHelp();
    });

    document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && overlay.classList.contains('is-open')) {
            closeHelp();
        }
    });
});
