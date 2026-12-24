"""Channel-relative scores for an uploads snapshot (.psv).
score = views / median(views of same-channel long-form uploads aged >= MIN_AGE days, excluding the video itself).
Videos younger than MIN_AGE are scored but flagged 'young' and never ranked. Shorts (<=60 s) are excluded.
Ratios are approximate: older uploads have had longer to collect views."""
import csv, re, sys, statistics as st
from datetime import date
MIN_AGE = 7
def secs(d):
    h, m, s = (int(x or 0) for x in re.fullmatch(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', d).groups())
    return h*3600 + m*60 + s
src, snap = sys.argv[1], date.fromisoformat(sys.argv[2])
rows = [r for r in csv.DictReader(open(src, encoding='utf-8'), delimiter='|') if secs(r['duration']) > 60]
for r in rows:
    r['views'] = int(r['views']); r['age'] = (snap - date.fromisoformat(r['published'])).days
out = csv.writer(sys.stdout)
out.writerow(['channel','video_id','published','age_days','minutes','views','peer_median','peers','score','flag','title'])
for ch in dict.fromkeys(r['channel'] for r in rows):
    mine = [r for r in rows if r['channel'] == ch]
    for r in mine:
        peers = [p['views'] for p in mine if p is not r and p['age'] >= MIN_AGE]
        med = st.median(peers) if len(peers) >= 5 else None
        flag = 'young' if r['age'] < MIN_AGE else ('unranked' if med is None else '')
        out.writerow([ch, r['video_id'], r['published'], r['age'], round(secs(r['duration'])/60, 1), r['views'],
                      round(med) if med else '', len(peers), f"{r['views']/med:.2f}" if med else '', flag, r['title']])
