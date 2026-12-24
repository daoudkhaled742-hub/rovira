import { getArticles, getProjects } from '../lib/content';
import { sections } from '../lib/i18n';
import { absolute, launched, localPath, type Lang } from '../lib/site';

type Page = { path: string; langs: Lang[]; lastmod?: Partial<Record<Lang, Date>> };

export async function GET() {
  const ar = await getArticles('ar');
  const en = await getArticles('en');
  const slugs = [...new Set([...ar, ...en].map((a) => a.id))];
  const pages: Page[] = !launched ? [] : [
    ...['/', ...sections.map((s) => `/${s}/`), '/who-is-daoud-khalid/', '/track-record/', '/privacy/'].map((path) => ({ path, langs: ['ar', 'en'] as Lang[] })),
    ...(await getProjects()).map((p) => ({ path: `/projects/${p.id}/`, langs: ['ar', 'en'] as Lang[] })),
    ...slugs.map((id) => {
      const found = { ar: ar.find((a) => a.id === id), en: en.find((a) => a.id === id) };
      const langs = (['ar', 'en'] as Lang[]).filter((l) => found[l]);
      return { path: `/articles/${id}/`, langs, lastmod: Object.fromEntries(langs.map((l) => [l, found[l]!.data.updated ?? found[l]!.data.date])) };
    }),
  ];
  const urls = pages.flatMap((p) => p.langs.map((lang) => {
    const alternates = p.langs.length < 2 ? '' : [...p.langs.map((l) => [l, l] as const), ['x-default', 'ar'] as const]
      .map(([code, l]) => `<xhtml:link rel="alternate" hreflang="${code}" href="${absolute(localPath(l, p.path))}"/>`).join('');
    const mod = p.lastmod?.[lang];
    return `<url><loc>${absolute(localPath(lang, p.path))}</loc>${mod ? `<lastmod>${mod.toISOString().slice(0, 10)}</lastmod>` : ''}${alternates}</url>`;
  }));
  return new Response(
    `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n${urls.join('\n')}\n</urlset>\n`,
    { headers: { 'Content-Type': 'application/xml; charset=utf-8' } },
  );
}
