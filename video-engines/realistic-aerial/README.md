# ستايل "داود جديد" (تصوير جوي واقعي)

نفس كاميرا وتوقيت `paper-maquette`، بس بمدينة واقعية: بنايات بشبابيك، أسفلت، مزارع، نهر، جبال، شمس وضباب، ولوحات نص غامقة.

قبل الرندر انسخ من `../paper-maquette`: `three.js`، الخطوط `*.woff2`، و`logo0.png`. ويحتاج `tl.json` (من `voice.py`) و`me.jpg`.

```
python3 -m http.server 8100 &
node render.cjs frames rovira -r 0 1321 0 1
node render-card.cjs card rovira 0 1321 0 1
```

الصوت والموسيقى والمؤثرات من سكربتات `paper-maquette`.
