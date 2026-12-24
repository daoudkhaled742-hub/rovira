// Checks the built site in dist/. Run after a build: npm test
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { parse } from 'node-html-parser';

const DIST = process.env.OUT_DIR ?? 'dist';
const BASE = process.env.BASE_PATH ?? '';
const errors = [];
const fail = (page, message) => errors.push(`${page}: ${message}`);
const walk = (dir) => readdirSync(dir).flatMap((f) => (statSync(join(dir, f)).isDirectory() ? walk(join(dir, f)) : [join(dir, f)]));
const pages = new Map(
  walk(DIST).filter((f) => f.endsWith('.html') && !f.startsWith(join(DIST, 'admin')))
    .map((f) => ['/' + f.slice(DIST.length + 1).replace(/index\.html$/, ''), parse(readFileSync(f, 'utf8'))]),
);
const sitemap = existsSync(join(DIST, 'sitemap.xml')) ? readFileSync(join(DIST, 'sitemap.xml'), 'utf8') : '';
const listed = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
const home = pages.get('/');
const launched = Boolean(home.querySelector('link[rel=canonical]'));
const origin = launched ? new URL(home.querySelector('link[rel=canonical]').getAttribute('href')).origin : '';
const seen = { title: new Map(), description: new Map() };
let linkCount = 0;

const exists = (path) => {
  if (!path.startsWith(`${BASE}/`)) return false;
  const clean = decodeURI(path.split(/[?#]/)[0]).slice(BASE.length);
  return pages.has(clean) || (!clean.endsWith('/') && existsSync(join(DIST, clean))) ;
};

for (const [url, doc] of pages) {
  const get = (sel, attr) => doc.querySelector(sel)?.getAttribute(attr);
  const is404 = url === '/404.html';
  const lang = url.startsWith('/en/') ? 'en' : 'ar';
  const title = doc.querySelector('title')?.text ?? '';
  const description = get('meta[name=description]', 'content') ?? '';

  if (get('html', 'lang') !== lang || get('html', 'dir') !== (lang === 'ar' ? 'rtl' : 'ltr')) fail(url, 'wrong lang or dir');
  if (doc.querySelectorAll('h1').length !== 1) fail(url, 'must have exactly one h1');
  if (title.length < 10 || title.length > 75) fail(url, `title length ${title.length}`);
  if (description.length < 50 || description.length > 170) fail(url, `description length ${description.length}`);
  if (!is404 && !/داود خالد|Daoud Khalid/.test(title)) fail(url, 'name missing from title');
  for (const [key, value] of Object.entries({ title, description })) {
    if (seen[key].has(value)) fail(url, `same ${key} as ${seen[key].get(value)}`);
    seen[key].set(value, url);
  }
  for (const tag of ['og:title', 'og:description', 'og:image', 'og:type']) if (!get(`meta[property="${tag}"]`, 'content')) fail(url, `missing ${tag}`);
  const og = get('meta[property="og:image"]', 'content').replace(origin, '');
  if (!exists(og)) fail(url, `share image not found: ${og}`);
  for (const img of doc.querySelectorAll('img')) if (img.getAttribute('alt') === undefined) fail(url, 'image without alt');
  if (doc.querySelectorAll('script').some((s) => !s.getAttribute('src') && s.getAttribute('type') !== 'application/ld+json')) fail(url, 'inline script (blocked by CSP)');

  for (const el of doc.querySelectorAll('a[href], link[href], script[src], img[src]')) {
    const target = el.getAttribute('href') ?? el.getAttribute('src');
    if (target.startsWith('/')) { linkCount++; if (!exists(target)) fail(url, `broken link ${target}`); }
    else if (target.startsWith('#') && !doc.querySelector(target)) fail(url, `broken anchor ${target}`);
  }

  const robots = get('meta[name=robots]', 'content');
  if (!launched || is404) { if (robots !== 'noindex') fail(url, 'must be noindex'); if (!launched) continue; }
  if (doc.querySelector('[data-slot]')) fail(url, 'owner placeholder visible after launch');
  if (is404) continue;
  if (!robots.startsWith('index')) fail(url, 'not indexable');
  const canonical = get('link[rel=canonical]', 'href');
  if (canonical !== origin + BASE + url) fail(url, `canonical is ${canonical}`);
  if (!listed.includes(canonical)) fail(url, 'missing from sitemap');
  for (const alt of doc.querySelectorAll('link[hreflang]')) {
    const peer = pages.get(alt.getAttribute('href').replace(origin + BASE, ''));
    if (!peer) fail(url, `hreflang target missing: ${alt.getAttribute('href')}`);
    else if (!peer.querySelectorAll('link[hreflang]').some((l) => l.getAttribute('href') === canonical)) fail(url, 'hreflang not reciprocal');
  }
  try {
    const graph = JSON.parse(doc.querySelector('script[type="application/ld+json"]').text)['@graph'];
    const person = graph.find((n) => n['@type'] === 'Person');
    const names = [person.name, ...person.alternateName];
    if (!names.includes('داود خالد') || !names.includes('Daoud Khalid')) fail(url, 'Person schema lacks a name');
  } catch (e) { fail(url, `structured data: ${e.message}`); }
}
for (const loc of listed) if (!pages.has(loc.replace(origin + BASE, ''))) fail('sitemap.xml', `unknown page ${loc}`);
// In a subfolder there is no robots.txt: only the one at the root of a host counts.
const robotsTxt = launched && !BASE ? readFileSync(join(DIST, 'robots.txt'), 'utf8') : '';
if (launched && !BASE && !robotsTxt.includes(`Sitemap: ${origin}/sitemap.xml`)) fail('robots.txt', 'no sitemap line');

console.log(`${launched ? 'Launched' : 'Setup'} mode: ${pages.size} pages, ${linkCount} internal links, ${listed.length} sitemap entries`);
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
console.log('All checks passed');
