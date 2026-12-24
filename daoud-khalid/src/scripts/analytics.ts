/** Google Analytics, loaded only when an ID is configured and only after the visitor agrees. */
const id = document.body.dataset.ga;
const bar = document.querySelector<HTMLElement>('[data-consent]');
const KEY = 'analytics-consent';

const read = () => { try { return localStorage.getItem(KEY); } catch { return null; } };
const save = (value: string) => { try { localStorage.setItem(KEY, value); } catch { /* private mode */ } };

declare global { interface Window { dataLayer: unknown[] } }

function load(gaId: string) {
  window.dataLayer = window.dataLayer || [];
  // gtag.js requires the `arguments` object itself, not an array.
  function gtag(..._args: unknown[]) { window.dataLayer.push(arguments); }
  gtag('js', new Date());
  gtag('config', gaId);
  const script = document.createElement('script');
  script.async = true;
  script.src = `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(gaId)}`;
  document.head.append(script);
}

if (id && bar) {
  const choice = read();
  if (choice === 'yes') load(id);
  else if (choice !== 'no') bar.hidden = false;

  document.querySelector('[data-consent-open]')?.addEventListener('click', () => {
    bar.hidden = false;
    bar.querySelector('button')?.focus();
  });
  bar.querySelectorAll<HTMLElement>('[data-consent-set]').forEach((button) =>
    button.addEventListener('click', () => {
      const before = read();
      const next = button.dataset.consentSet!;
      save(next);
      bar.hidden = true;
      if (next === 'yes' && before !== 'yes') load(id);
      // Withdrawing consent: reload so the running script stops.
      if (next === 'no' && before === 'yes') location.reload();
    }),
  );
}
export {};
