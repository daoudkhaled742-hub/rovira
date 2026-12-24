import { NAME, absolute, localPath, pick, profile, socials, type Lang } from './site';

type Node = Record<string, unknown>;
export type Crumb = { name: string; path: string };

const personId = () => absolute('/#person');
const siteId = () => absolute('/#website');
export const personRef = () => ({ '@id': personId() });

/** The Person entity. Only facts that have been filled in are included. */
function person(lang: Lang, image?: string): Node {
  const jobTitle = pick(profile.jobTitle, lang);
  const city = pick(profile.city, lang);
  const sameAs = socials.map((s) => s.url).filter(Boolean);
  return {
    '@type': 'Person',
    '@id': personId(),
    name: NAME[lang],
    alternateName: [NAME[lang === 'ar' ? 'en' : 'ar'], ...profile.nameVariants],
    url: absolute('/'),
    description: pick(profile.intro, lang),
    knowsAbout: lang === 'ar' ? ['التسويق العقاري', 'الاستشارات العقارية', 'العقارات'] : ['Real estate marketing', 'Property consulting', 'Real estate'],
    ...(image && { image: absolute(image) }),
    ...(jobTitle && { jobTitle }),
    ...(city && { workLocation: { '@type': 'Place', name: city } }),
    ...(sameAs.length && { sameAs }),
  };
}

export function pageGraph(o: {
  lang: Lang; path: string; type: string; title: string; description: string;
  personImage?: string; crumbs: Crumb[]; extra?: Node;
}): Node {
  const url = absolute(localPath(o.lang, o.path));
  const aboutPerson = o.type === 'ProfilePage';
  return {
    '@context': 'https://schema.org',
    '@graph': [
      person(o.lang, o.personImage),
      { '@type': 'WebSite', '@id': siteId(), url: absolute('/'), name: NAME[o.lang], alternateName: NAME[o.lang === 'ar' ? 'en' : 'ar'], inLanguage: ['ar', 'en'], publisher: personRef() },
      {
        '@type': o.type, '@id': `${url}#webpage`, url, name: o.title, description: o.description, inLanguage: o.lang, isPartOf: { '@id': siteId() },
        ...(aboutPerson ? { mainEntity: personRef() } : { about: personRef() }),
      },
      ...(o.crumbs.length
        ? [{ '@type': 'BreadcrumbList', itemListElement: o.crumbs.map((c, i) => ({ '@type': 'ListItem', position: i + 1, name: c.name, item: absolute(c.path) })) }]
        : []),
      ...(o.extra ? [o.extra] : []),
    ],
  };
}
