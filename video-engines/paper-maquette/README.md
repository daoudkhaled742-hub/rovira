# ستايل المجسّم الورقي

محرك ريلز 9:16 (1080×1920، 30 إطار): مجسّم معماري ثلاثي الأبعاد من الورق، بلقطة كاميرا وحدة، ونصوص على قصاصات ورق.

- `main.js`: المشاهد. أوقاتها بالثابت `T`، ومسار الكاميرا بالمصفوفة `K`، والنصوص بأسطر `pp(...)`.
- `audio.py`: الموسيقى والمؤثرات، وأوقاتها بالثابت `T` لازم تطابق `main.js`. يحتاج numpy.
- النهاية: `rovira` أو `daoud`.

```
python3 -m http.server 8099 &
node render.cjs frames rovira -r 0 1305 0 1
python3 audio.py
ffmpeg -framerate 30 -i frames/%05d.jpg -i mix.wav -af volume=3.8dB,alimiter=limit=0.84 -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest out.mp4
```

كارت الصورة وموجات الصوت: `card.html` و`render-card.cjs`. يحتاج `me.jpg` (512×640) و`env.json` (شدة الصوت، 60 قيمة بالثانية)، ويطلع طبقة شفافة تتركب فوق الفيديو بـ ffmpeg overlay.
