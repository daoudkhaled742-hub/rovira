# الموقع الشخصي: داود خالد | Daoud Khalid

موقع ثابت بالعربية (`/`) والإنكليزية (`/en/`)، مبني بـ [Astro](https://astro.build)، ومعه لوحة تحكم على `/admin/`.

## وضع التجهيز ووضع الإطلاق

| | الدومين فارغ (تجهيز) | الدومين مضاف (إطلاق) |
|---|---|---|
| الأماكن الفارغة | تظهر بإطار متقطع | تختفي |
| المسودات | تظهر | لا تُنشر |
| Google | `noindex` | قابل للفهرسة، مع canonical وsitemap وبيانات Person |

الدومين هو حقل `siteUrl` في `src/content/settings.json`، أو «الإعدادات والروابط» في لوحة التحكم.

## أين المحتوى؟

| المحتوى | الملف |
|---|---|
| الدومين، الأرقام، الحسابات، رموز Google | `src/content/settings.json` |
| الصورة، المسمى، النبذة، المسيرة | `src/content/profile.json` |
| مجالات الخبرة | `src/content/expertise.json` |
| المقالات | `src/content/articles/ar` و`src/content/articles/en` |
| المشاريع والمعرض | `src/content/projects` و`src/content/gallery` |
| الصور | `src/assets/media` |
| نصوص الواجهة وعناوين Google | `src/lib/i18n.ts` |

المقال وترجمته يحملان اسم الملف نفسه في المجلدين. صورتا المشاركة `public/og-ar.png` و`public/og-en.png` ثابتتان، وتُستبدلان يدوياً بمقاس 1200×630.

## الأوامر

```bash
npm install
npm run dev      # معاينة محلية
npm run build    # البناء في dist/
npm test         # بعد البناء: الروابط، العناوين، hreflang، الخريطة، البيانات المنظمة
npm run check    # فحص الأنواع
npm run status   # ما الذي بقي ناقصاً
```

## النشر على Cloudflare

1. ادمج هذا الفرع في `main`.
2. من Cloudflare: Workers & Pages ← Create ← استيراد مستودع GitHub.
3. المجلد الجذر `daoud-khalid`، أمر البناء `npm run build`، أمر النشر `npx wrangler deploy`.
4. من إعدادات المشروع أضف الدومين (Custom domain)، ثم اكتب `https://الدومين` في `siteUrl`.

كل تعديل يصل إلى `main` يُنشر تلقائياً.

## لوحة التحكم

افتح `/admin/` واختر الدخول برمز (Access Token). أنشئ الرمز من GitHub: Settings ← Developer settings ← Fine-grained tokens، لهذا المستودع فقط، بصلاحية Contents: Read and write. لا تشارك الرمز مع أحد.

إذا نُقل الموقع إلى مستودع مستقل، عدّل `repo` والمسارات في `public/admin/config.yml`.

## الربط مع Google

1. [Search Console](https://search.google.com/search-console): أضف الدومين وتحقق منه عبر سجل DNS، ثم أرسل `sitemap.xml` واطلب فهرسة `/` و`/en/` و`/about/`.
2. [Analytics](https://analytics.google.com): أنشئ خاصية ويب وضع المعرّف `G-…` في `analyticsId`. لا يعمل إلا بعد موافقة الزائر.
3. افحص البيانات المنظمة عبر [Rich Results Test](https://search.google.com/test/rich-results).
