import settings from '../content/settings.json';
import profileJson from '../content/profile.json';
import expertiseJson from '../content/expertise.json';
import achievementsJson from '../content/achievements.json';

export type Lang = 'ar' | 'en';
export type Both = { ar: string; en: string };
type CareerEntry = { period: string; title: Both; place: Both; description: Both };

export const NAME: Both = { ar: 'داود خالد', en: 'Daoud Khalid' };
const filled = (items: string[]) => items.map((item) => item.trim()).filter(Boolean);

export const profile = { ...profileJson, nameVariants: filled(profileJson.nameVariants) } as Omit<typeof profileJson, 'career' | 'education' | 'nameVariants'> & {
  career: CareerEntry[];
  education: Omit<CareerEntry, 'description'>[];
  nameVariants: string[];
};
export const expertise = expertiseJson;
export { settings };

type Achievement = { title: Both; description: Both; date: string; sourceName: string; sourceUrl: string };

/** Reads a public web address. Throws on a typo, so a wrong domain can never go live unnoticed. */
function readSiteUrl(): string {
  const raw = (process.env.SITE_URL || settings.siteUrl || '').trim();
  if (!raw) return '';
  const url = new URL(raw);
  if (url.protocol !== 'https:' || url.pathname !== '/') {
    throw new Error(`siteUrl must look like https://example.com (got "${raw}")`);
  }
  return url.origin;
}

export const siteUrl = readSiteUrl();
/**
 * Until a domain is set the site is in setup mode: empty spots are labelled,
 * drafts are visible, and every page asks search engines not to index it.
 */
export const launched = siteUrl !== '';

/** Subfolder on GitHub Pages, e.g. "/rovira/daoud". Empty on a domain of its own. */
export const base = import.meta.env.BASE_URL.replace(/\/$/, '');

export const absolute = (path: string) => siteUrl + path;
export const homeUrl = () => absolute(localPath('ar'));
export const localPath = (lang: Lang, path = '/') => base + (lang === 'en' ? `/en${path}` : path);

/** Text in the page language, falling back to the other one when it is missing. */
export const pick = (text: Both, lang: Lang) => text[lang] || text[lang === 'ar' ? 'en' : 'ar'];

export const paragraphs = (text: string) => text.split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean);

const webLink = (value: string) => (/^https?:\/\//.test(value) ? value : '');

export const socials = [
  { id: 'instagram', label: 'Instagram', url: webLink(settings.instagram) },
  { id: 'facebook', label: 'Facebook', url: webLink(settings.facebook) },
  { id: 'tiktok', label: 'TikTok', url: webLink(settings.tiktok) },
  { id: 'linkedin', label: 'LinkedIn', url: webLink(settings.linkedin) },
];
/** Every official account, including the extra ones added in the dashboard. */
export const officialProfiles = [
  ...socials,
  ...(settings.otherProfiles as { label: string; url: string }[]).map((p) => ({ id: 'other', label: p.label, url: webLink(p.url) })),
].filter((p) => p.url);

/** Only achievements that link to a public source are ever shown. */
export const achievements = (achievementsJson.items as Achievement[])
  .filter((a) => webLink(a.sourceUrl))
  .sort((a, b) => b.date.localeCompare(a.date));

export const languagesOf = (lang: Lang) => pick(profile.languages, lang).split(/[,،]/).map((l) => l.trim()).filter(Boolean);
export const companyUrl = webLink(profile.company.url);
/** Accounts of the company, kept apart from the personal ones so the two identities are not mixed up. */
export const companyAccounts = ((profile.company.accounts ?? []) as { label: string; url: string }[]).filter((a) => a.label && webLink(a.url));

export const whatsappNumber = settings.whatsapp.replace(/\D/g, '');

export const formatDate = (date: Date, lang: Lang) =>
  new Intl.DateTimeFormat(lang === 'ar' ? 'ar-IQ-u-nu-latn' : 'en-GB', {
    day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC',
  }).format(date);

/** Paths for `[...lang]` routes: Arabic at the root, English under /en. */
export const langPaths = () => [
  { params: { lang: undefined }, props: { lang: 'ar' as Lang } },
  { params: { lang: 'en' }, props: { lang: 'en' as Lang } },
];
