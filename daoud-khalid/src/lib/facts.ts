import { NAME, companyUrl, expertise, homeUrl, languagesOf, officialProfiles, pick, profile, settings, siteUrl, whatsappNumber, type Lang } from './site';

type Row = { label: string; value: string; href?: string };

/**
 * Builds the "Who is" page from what the owner has filled in, and nothing else.
 * A fact that is missing produces no sentence.
 */
export function whoIs(lang: Lang) {
  const ar = lang === 'ar';
  const name = NAME[lang];
  const job = pick(profile.jobTitle, lang);
  const city = pick(profile.city, lang);
  const company = pick(profile.company.name, lang);
  const languages = languagesOf(lang).join(ar ? '، ' : ', ');
  const areas = expertise.areas.map((a) => pick(a.title, lang));
  const areaList = new Intl.ListFormat(lang, { type: 'conjunction' }).format(ar ? areas : areas.map((a) => a.toLowerCase()));
  const accounts = new Intl.ListFormat(lang, { type: 'conjunction' }).format(officialProfiles.map((p) => p.label));

  const summary = ar
    ? `داود خالد (بالإنكليزية: Daoud Khalid) يعمل في مجال العقارات، وتحديداً في ${areaList}.`
    : `Daoud Khalid (Arabic: داود خالد) works in real estate, specifically in ${areaList}.`;
  const more = [
    job && (ar ? `مسماه المهني: ${job}.` : `Job title: ${job}.`),
    company && (ar ? `جهة عمله: ${company}.` : `Works with: ${company}.`),
    city && (ar ? `مقر عمله: ${city}.` : `Based in: ${city}.`),
  ].filter(Boolean).join(' ');

  const rows: Row[] = [
    { label: ar ? 'الاسم بالعربية' : 'Name in Arabic', value: NAME.ar },
    { label: ar ? 'الاسم بالإنكليزية' : 'Name in English', value: NAME.en },
    ...(profile.nameVariants.length ? [{ label: ar ? 'كتابات أخرى' : 'Other spellings', value: profile.nameVariants.join(ar ? '، ' : ', ') }] : []),
    { label: ar ? 'المجال' : 'Field', value: ar ? 'العقارات' : 'Real estate' },
    { label: ar ? 'التخصص' : 'Specialism', value: areas.join(ar ? '، ' : ', ') },
    { label: ar ? 'المسمى المهني' : 'Job title', value: job },
    { label: ar ? 'جهة العمل' : 'Works with', value: company, href: companyUrl },
    { label: ar ? 'المدينة' : 'Based in', value: city },
    { label: ar ? 'اللغات' : 'Languages', value: languages },
    { label: ar ? 'الموقع الرسمي' : 'Official website', value: siteUrl && homeUrl().replace(/^https:\/\/|\/$/g, ''), href: homeUrl() },
  ].filter((r) => r.value);

  const contacts = [whatsappNumber && (ar ? 'واتساب' : 'WhatsApp'), settings.phone && (ar ? 'الهاتف' : 'phone'), settings.email && (ar ? 'البريد الإلكتروني' : 'email')].filter((c) => !!c) as string[];

  const questions = [
    { q: ar ? 'ما مجال عمل داود خالد؟' : 'What does Daoud Khalid do?', a: `${ar ? `يعمل داود خالد في ${areaList}.` : `Daoud Khalid works in ${areaList}.`} ${expertise.areas.map((x) => `${pick(x.title, lang)}: ${pick(x.text, lang)}`).join(' ')}` },
    { q: ar ? 'كيف يُكتب اسم داود خالد بالإنكليزية؟' : 'How is Daoud Khalid written in Arabic?', a: ar ? 'يُكتب Daoud Khalid.' : 'It is written داود خالد.' },
    ...(city ? [{ q: ar ? 'أين يعمل داود خالد؟' : 'Where is Daoud Khalid based?', a: ar ? `مقر عمل داود خالد في ${city}.` : `Daoud Khalid is based in ${city}.` }] : []),
    ...(officialProfiles.length ? [{ q: ar ? 'ما الحسابات الرسمية لداود خالد؟' : 'What are the official accounts of Daoud Khalid?', a: ar ? `حساباته الرسمية على ${accounts}، وروابطها في هذه الصفحة. أي حساب آخر باسمه غير مدرج هنا ليس مؤكداً من هذا الموقع.` : `The official accounts are on ${accounts}, linked on this page. Any other account using the name is not confirmed by this website.` }] : []),
    ...(contacts.length ? [{ q: ar ? 'كيف أتواصل مع داود خالد؟' : 'How can I contact Daoud Khalid?', a: ar ? `عبر ${new Intl.ListFormat('ar', { type: 'disjunction' }).format(contacts)}، والتفاصيل في صفحة التواصل.` : `By ${new Intl.ListFormat('en', { type: 'disjunction' }).format(contacts)}. The details are on the contact page.` }] : []),
  ];
  return { name, summary, more, rows, questions };
}
