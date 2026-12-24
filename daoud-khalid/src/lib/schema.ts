import { NAME, absolute, companyAccounts, companyUrl, homeUrl, languagesOf, localPath, officialProfiles, pick, profile, type Lang } from './site';
import { whoIs } from './facts';

type Node = Record<string, unknown>;
export type Crumb = { name: string; path: string };

const personId = () => `${homeUrl()}#person`;
const siteId = () => `${homeUrl()}#website`;
export const personRef = () => ({ '@id': personId() });

/** The Person entity. Only facts that have been filled in are included. */
function person(lang: Lang, image?: string): Node {
  const jobTitle = pick(profile.jobTitle, lang);
  const city = pick(profile.city, lang);
  const sameAs = officialProfiles.map((s) => s.url);
  const company = pick(profile.company.name, lang);
  const languages = languagesOf(lang);
  const schools = profile.education.map((e) => pick(e.place, lang)).filter(Boolean);
  return {
    '@type': 'Person',
    '@id': personId(),
    name: NAME[lang],
    alternateName: [NAME[lang === 'ar' ? 'en' : 'ar'], ...profile.nameVariants],
    url: homeUrl(),
    mainEntityOfPage: absolute(localPath(lang, '/who-is-daoud-khalid/')),
    description: whoIs(lang).summary,
    knowsAbout: lang === 'ar' ? ['التسويق العقاري', 'الاستشارات العقارية', 'العقارات'] : ['Real estate marketing', 'Property consulting', 'Real estate'],
    ...(image && { image: absolute(image) }),
    ...(jobTitle && { jobTitle }),
    ...(city && { workLocation: { '@type': 'Place', name: city } }),
    ...(company && { worksFor: { '@type': 'Organization', name: company, ...(companyUrl && { url: companyUrl }), ...(companyAccounts.length && { sameAs: companyAccounts.map((a) => a.url) }) } }),
    ...(languages.length && { knowsLanguage: languages }),
    ...(schools.length && { alumniOf: schools.map((name) => ({ '@type': 'EducationalOrganization', name })) }),
    ...(sameAs.length && { sameAs }),
  };
}

export function pageGraph(o: {
  lang: Lang; path: string; type: string; title: string; description: string;
  personImage?: string; dateModified?: string; crumbs: Crumb[]; extra?: Node;
}): Node {
  const url = absolute(localPath(o.lang, o.path));
  const aboutPerson = o.type === 'ProfilePage';
  return {
    '@context': 'https://schema.org',
    '@graph': [
      person(o.lang, o.personImage),
      { '@type': 'WebSite', '@id': siteId(), url: homeUrl(), name: NAME[o.lang], alternateName: NAME[o.lang === 'ar' ? 'en' : 'ar'], inLanguage: ['ar', 'en'], publisher: personRef() },
      {
        '@type': o.type, '@id': `${url}#webpage`, url, name: o.title, description: o.description, inLanguage: o.lang, isPartOf: { '@id': siteId() },
        ...(o.dateModified && { dateModified: o.dateModified }),
        ...(aboutPerson ? { mainEntity: personRef() } : { about: personRef() }),
      },
      ...(o.crumbs.length
        ? [{ '@type': 'BreadcrumbList', itemListElement: o.crumbs.map((c, i) => ({ '@type': 'ListItem', position: i + 1, name: c.name, item: absolute(c.path) })) }]
        : []),
      ...(o.extra ? [o.extra] : []),
    ],
  };
}
