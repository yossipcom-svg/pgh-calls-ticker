"""Fetch the Israel Innovation Authority calls-for-proposals RSS feed and write calls.json."""
import json, sys, urllib.request, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from datetime import date

FEED = "https://innovationisrael.org.il/kol_kore/feed/"
MAX_ITEMS = 10

req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0 (calls-ticker)"})
xml = urllib.request.urlopen(req, timeout=30).read()
items = []
for it in ET.fromstring(xml).iter("item"):
    title = (it.findtext("title") or "").strip()
    link = (it.findtext("link") or "").strip()
    pub = it.findtext("pubDate")
    if not title or not link.startswith("https://innovationisrael.org.il/"):
        continue
    d = parsedate_to_datetime(pub).date().isoformat() if pub else ""
    items.append({"title": title, "date": d, "link": link})
items.sort(key=lambda x: x["date"], reverse=True)
if not items:  # keep the previous file rather than publish an empty ticker
    sys.exit("feed returned no items; keeping previous calls.json")
json.dump({"updated": date.today().isoformat(), "items": items[:MAX_ITEMS]},
          open("calls.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"wrote {len(items[:MAX_ITEMS])} items")
