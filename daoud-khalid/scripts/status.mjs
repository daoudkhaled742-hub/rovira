// Lists what is still missing before launch. Run: npm run status
import { readFileSync, readdirSync } from 'node:fs';
const json = (p) => JSON.parse(readFileSync(`src/content/${p}`, 'utf8'));
const files = (d, ext) => readdirSync(`src/content/${d}`).filter((f) => f.endsWith(ext));
const s = json('settings.json');
const p = json('profile.json');
const published = (lang) => files(`articles/${lang}`, '.md').filter((f) => !/^draft:\s*true\s*$/m.test(readFileSync(`src/content/articles/${lang}/${f}`, 'utf8'))).length;
const a = json('achievements.json');
const rows = [
  ['الدومين', s.siteUrl], ['واتساب أو بريد إلكتروني', s.whatsapp || s.email],
  ['Instagram', s.instagram], ['Facebook', s.facebook], ['TikTok', s.tiktok], ['LinkedIn', s.linkedin],
  ['الصورة الشخصية', p.portrait], ['المسمى المهني (عربي وإنكليزي)', p.jobTitle.ar && p.jobTitle.en],
  ['النبذة (عربي وإنكليزي)', p.bio.ar && p.bio.en], ['المسيرة المهنية', p.career.length], ['جهة العمل', p.company.name.ar && p.company.name.en], ['اللغات', p.languages.ar && p.languages.en],
  ['التعليم والشهادات (إن وُجدت)', p.education.length], ['إنجاز موثق بمصدر (إن وُجد)', a.items.length],
  ['مشروع واحد على الأقل', files('projects', '.json').length], ['صورة أو فيديو في المعرض', files('gallery', '.json').length],
  ['مقال عربي منشور', published('ar')], ['مقال إنكليزي منشور', published('en')],
  ['Google Analytics (اختياري)', s.analyticsId],
];
for (const [label, ok] of rows) console.log(`${ok ? '✓' : '✗'} ${label}`);
