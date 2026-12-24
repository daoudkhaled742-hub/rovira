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
| الإنجازات الموثقة (لا تظهر بلا مصدر) | `src/content/achievements.json` |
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
npm run test:crawl -- https://الدومين   # زيارة الموقع كما تزوره محركات البحث والذكاء الاصطناعي
npm run check    # فحص الأنواع
npm run status   # ما الذي بقي ناقصاً
```

## النشر المجاني على GitHub Pages

`npm run publish:github` يبني الموقع في المجلد `daoud/` بجذر المستودع. بعد رفعه إلى `main` يظهر على:

`https://daoudkhaled742-hub.github.io/rovira/daoud/`

- للإطلاق الرسمي من هذا العنوان ضع `https://daoudkhaled742-hub.github.io` في `siteUrl` ثم أعد الأمر.
- الموقع المنشور هنا لا يتحدث وحده: أعد الأمر بعد كل تعديل في المحتوى.
- في Search Console استخدم نوع URL prefix بالعنوان الكامل، وضع رمز التحقق في `googleVerification`.
- لا يوجد `robots.txt` خاص بهذا العنوان لأنه مجلد فرعي، ولذلك كل الزواحف مسموحة.

## النشر على Cloudflare (اختياري، مع دومين خاص)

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

## الظهور في إجابات الذكاء الاصطناعي

- صفحة `/who-is-daoud-khalid/` هي المرجع الأساسي. كل جملة فيها تُبنى من `profile.json` و`settings.json` و`expertise.json`، والمعلومة الناقصة لا تظهر.
- الزواحف المسموح لها مكتوبة بالاسم في `src/pages/robots.txt.ts`، ومنها OAI-SearchBot وGooglebot وClaude-SearchBot. زاحفا التدريب GPTBot وClaudeBot مسموحان أيضاً، ويمكن منعهما دون التأثير في الظهور في البحث.
- على Cloudflare تأكد أن إعدادات الزواحف تسمح لفئة AI Search، لأن منعها هناك يتجاوز `robots.txt`.
- أضف الموقع إلى [Bing Webmaster Tools](https://www.bing.com/webmasters) أيضاً.
- لا يوجد وسم أو ملف يضمن الاستشهاد. ما يساعد هو معلومات متطابقة في كل حساباتك، وذكرك في مواقع مستقلة.
