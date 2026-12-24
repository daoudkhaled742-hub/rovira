/** Photo viewer and click-to-load YouTube players. */
const dialog = document.querySelector<HTMLDialogElement>('[data-viewer]');
const image = dialog?.querySelector('img');
const caption = dialog?.querySelector('p');

document.querySelectorAll<HTMLAnchorElement>('a[data-photo]').forEach((link) =>
  link.addEventListener('click', (event) => {
    if (!dialog || !image || !caption || event.metaKey || event.ctrlKey) return;
    event.preventDefault();
    image.src = link.href;
    image.alt = caption.textContent = link.dataset.photo ?? '';
    dialog.showModal();
  }),
);
dialog?.addEventListener('click', (event) => {
  if (event.target !== image) dialog.close();
});

document.querySelectorAll<HTMLButtonElement>('button[data-youtube]').forEach((button) =>
  button.addEventListener('click', () => {
    const frame = document.createElement('iframe');
    frame.src = `https://www.youtube-nocookie.com/embed/${button.dataset.youtube}?autoplay=1`;
    frame.title = button.dataset.title ?? '';
    frame.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    frame.allowFullscreen = true;
    frame.referrerPolicy = 'strict-origin-when-cross-origin';
    button.replaceWith(frame);
    frame.focus();
  }),
);
export {};
