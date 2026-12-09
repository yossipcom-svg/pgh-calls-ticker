# פס גולל של קולות קוראים – רשות החדשנות

- `index.html` – הווידג'ט (עברית, RTL, כפתור עצירה לפי דרישות נגישות, עצירה במעבר עכבר).
- `calls.json` – הנתונים; מתעדכן אוטומטית.
- `scripts/fetch_calls.py` – מושך את https://innovationisrael.org.il/kol_kore/feed/ וכותב calls.json.
- `.github/workflows/update.yml` – מריץ את הסקריפט כל יום ומפרסם ב-GitHub Pages.

הטמעה באתר (רכיב HTML בעורך):

```html
<iframe src="https://<github-user>.github.io/<repo>/" title="קולות קוראים ברשות החדשנות"
        style="width:100%;height:52px;border:0;" loading="lazy"></iframe>
```
