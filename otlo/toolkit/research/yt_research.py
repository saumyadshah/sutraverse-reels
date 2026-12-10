#!/usr/bin/env python3
"""OTLO free research desk (runs in GitHub Actions, which has open internet). Replaces paid vidIQ lookups.
Input  <dir>/research.json : {"seeds": ["gujarati film", "ambaa"], "geo": "IN-GJ", "days": 30}
Output <dir>/research_out.md + research_out.json
 1. Autocomplete (free, no key): what people type on YouTube and Google, in Gujarati and English contexts.
 2. Google Trends (free, unofficial pytrends): interest over 90 days in Gujarat + rising related queries.
 3. YouTube Data API v3 (free key, 10,000 units/day; search = 100 units): recent top videos for each seed,
    views, likes, comments, channel size, and an OUTLIER score = views / channel subscribers.
Every section degrades gracefully: a failure is written into the report, never silently dropped."""
import sys, os, json, time, urllib.request, urllib.parse, datetime
wd = sys.argv[1]; cfg = json.load(open(os.path.join(wd, 'research.json')))
seeds, geo, days = cfg['seeds'], cfg.get('geo', 'IN-GJ'), cfg.get('days', 30)
out, md = {'seeds': seeds, 'when': datetime.datetime.utcnow().isoformat() + 'Z'}, [f"# Research desk: {', '.join(seeds)}\n"]
def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (OTLO research)'})
    return urllib.request.urlopen(req, timeout=20).read().decode('utf-8', 'replace')
# 1 autocomplete
md.append('## 1. What people type (autocomplete)\n'); out['suggest'] = {}
for s in seeds:
    row = {}
    for ds, label in [('yt', 'YouTube'), ('', 'Google')]:
        for hl in ['gu', 'en']:
            try:
                q = urllib.parse.urlencode({'client': 'firefox', 'q': s, 'hl': hl, 'gl': 'IN', **({'ds': ds} if ds else {})})
                row[f'{label}-{hl}'] = json.loads(get('https://suggestqueries.google.com/complete/search?' + q))[1][:10]
            except Exception as e: row[f'{label}-{hl}'] = [f'(failed: {e})']
            time.sleep(.4)
    out['suggest'][s] = row
    md.append(f"**{s}**\n" + '\n'.join(f"- {k}: " + ' · '.join(v) for k, v in row.items()) + '\n')
# 2 trends
md.append('## 2. Google Trends (90 days, %s)\n' % geo)
try:
    from pytrends.request import TrendReq
    py = TrendReq(hl='en-IN', tz=330, timeout=(10, 25))
    kw = seeds[:5]; py.build_payload(kw, timeframe='today 3-m', geo=geo)
    iot = py.interest_over_time()
    if not iot.empty:
        last = iot.tail(14).mean().round(1).to_dict(); first = iot.head(14).mean().round(1).to_dict()
        out['trends'] = {k: {'first2w': first.get(k), 'last2w': last.get(k)} for k in kw}
        md += [f"- {k}: {first.get(k)} → {last.get(k)} (avg interest, first vs last 2 weeks)" for k in kw]
    rq = py.related_queries(); out['rising'] = {}
    for k in kw:
        r = rq.get(k, {}).get('rising')
        if r is not None and not r.empty:
            out['rising'][k] = r.head(8).to_dict('records'); md.append(f"- rising with *{k}*: " + ' · '.join(f"{x['query']} (+{x['value']})" for x in out['rising'][k]))
except Exception as e:
    md.append(f'- Trends unavailable this run: {e}')
md.append('')
# 3 YouTube Data API
key = os.environ.get('YT_API_KEY')
md.append('## 3. YouTube: recent top videos + outliers\n')
if not key:
    md.append('- No YT_API_KEY secret yet (free: Google Cloud console → enable YouTube Data API v3 → API key → GitHub secret YT_API_KEY).')
else:
    api = 'https://www.googleapis.com/youtube/v3/'; since = (datetime.datetime.utcnow() - datetime.timedelta(days=days)).strftime('%Y-%m-%dT%H:%M:%SZ')
    out['youtube'] = {}
    for s in seeds:
        try:
            q = urllib.parse.urlencode({'part': 'snippet', 'q': s, 'type': 'video', 'maxResults': 25, 'order': 'viewCount', 'publishedAfter': since,
                                        'regionCode': 'IN', 'relevanceLanguage': 'gu', 'key': key})
            items = json.loads(get(api + 'search?' + q))['items']
            ids = ','.join(i['id']['videoId'] for i in items)
            vids = json.loads(get(api + 'videos?' + urllib.parse.urlencode({'part': 'statistics,snippet,contentDetails', 'id': ids, 'key': key})))['items']
            chs = ','.join(sorted({v['snippet']['channelId'] for v in vids}))
            subs = {c['id']: int(c['statistics'].get('subscriberCount', 0) or 0) for c in json.loads(get(api + 'channels?' + urllib.parse.urlencode({'part': 'statistics', 'id': chs, 'key': key})))['items']}
            rows = []
            for v in vids:
                st, sn = v['statistics'], v['snippet']; views = int(st.get('viewCount', 0)); sb = subs.get(sn['channelId'], 0)
                rows.append({'title': sn['title'], 'channel': sn['channelTitle'], 'views': views, 'likes': int(st.get('likeCount', 0) or 0),
                             'comments': int(st.get('commentCount', 0) or 0), 'subs': sb, 'outlier': round(views / max(sb, 1000), 2),
                             'published': sn['publishedAt'][:10], 'duration': v['contentDetails']['duration'], 'url': 'https://youtu.be/' + v['id']})
            rows.sort(key=lambda r: -r['outlier']); out['youtube'][s] = rows
            md.append(f"**{s}** (last {days} days, by outlier score)\n\n| outlier | views | subs | title | channel |\n|---|---|---|---|---|")
            md += [f"| {r['outlier']}× | {r['views']:,} | {r['subs']:,} | [{r['title'][:70]}]({r['url']}) | {r['channel']} |" for r in rows[:10]]
            md.append('')
        except Exception as e:
            md.append(f'- {s}: YouTube API failed: {e}')
open(os.path.join(wd, 'research_out.md'), 'w').write('\n'.join(md))
json.dump(out, open(os.path.join(wd, 'research_out.json'), 'w'), ensure_ascii=False, indent=1)
print('\n'.join(md)[:3000])
