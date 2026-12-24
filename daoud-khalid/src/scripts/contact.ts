/** Turns the contact form into a ready WhatsApp message or email. Nothing is stored or sent by the site. */
const form = document.querySelector<HTMLFormElement>('[data-contact]');
form?.addEventListener('submit', (event) => {
  event.preventDefault();
  const data = new FormData(form);
  const value = (key: string) => String(data.get(key) ?? '').trim();
  const { whatsapp, email, greeting } = form.dataset;
  const text = `${greeting} ${value('name')}\n${value('topic')}\n\n${value('message')}`;
  const via = (event.submitter as HTMLButtonElement | null)?.value;
  if (via === 'whatsapp' && whatsapp) {
    window.open(`https://wa.me/${whatsapp}?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
  } else if (via === 'email' && email) {
    location.href = `mailto:${email}?subject=${encodeURIComponent(value('topic'))}&body=${encodeURIComponent(text)}`;
  }
});
export {};
