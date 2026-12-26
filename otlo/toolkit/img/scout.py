#!/usr/bin/env python3
"""OTLO Studio 4.0 · scout: download CANDIDATE real photos and clips for a Reel so the director can choose shots.
Runs in GitHub Actions (lab job `<dir> scout`). Reads <dir>/scout.json:
  {"queries": [{"q": "kite making Ahmedabad", "kind": "commons_image|commons_video|openverse_image|pexels_photo|pexels_video|pixabay_photo|pixabay_video", "n": 8}]}
Writes <dir>/scout/<kind>_<k>.<ext> (images max 1600 px, videos first 8 s, 720 px, no audio), scout/index.json with
title, author, licence and page URL for every file (only CC0 / PD / CC BY / CC BY-SA on Commons; Pexels licence),
and scout/sheet_<n>.jpg contact sheets labelled with each file's key."""
import os, sys, json, re, io, pathlib, subprocess, requests, time
from PIL import Image, ImageDraw
d = pathlib.Path(sys.argv[1]); cfg = json.load(open(d / 'scout.json')); out = d / 'scout'; out.mkdir(exist_ok=True)
UA = {"User-Agent": "OtloBot/1.0 (https://instagram.com/otlo.gujarat; saumyadshah@users.noreply.github.com)"}
OK = re.compile(r'^(cc0|public domain|pd|cc by(-sa)? ?[0-9.]*)', re.I)
PK = os.getenv('PEXELS_API_KEY'); XK = os.getenv('PIXABAY_API_KEY'); idx = json.load(open(out / 'index.json')) if (out / 'index.json').exists() else []
seen = {e['url'] for e in idx}; n = len(idx)

def strip(h): return re.sub('<[^>]+>', '', h or '').strip()

def save_img(data, key, meta):
    im = Image.open(io.BytesIO(data)).convert('RGB'); im.thumbnail((1600, 1600)); p = out / f'{key}.jpg'; im.save(p, quality=90)
    idx.append({**meta, 'key': key, 'file': p.name, 'w': im.width, 'h': im.height})

def save_vid(url, key, meta):
    p = out / f'{key}.mp4'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0', '-t', '8', '-i', url, '-an', '-vf', 'scale=720:-2', '-c:v', 'libx264', '-crf', '22', str(p)])
    if r.returncode == 0 and p.exists(): idx.append({**meta, 'key': key, 'file': p.name})

for qi, q in enumerate(cfg['queries']):
    kind, nmax = q['kind'], q.get('n', 8); got = 0
    try:
        if kind == 'enwiki_pageimage':      # the infobox image of an English Wikipedia article (e.g. a film poster, non-free: credit the owner)
            ims = requests.get('https://en.wikipedia.org/w/api.php', headers=UA, timeout=40, params={
                'action': 'parse', 'format': 'json', 'page': q['q'], 'prop': 'images'}).json()['parse']['images']
            ims = [f for f in ims if f.lower().endswith(('.jpg', '.jpeg', '.png')) and 'logo' not in f.lower()]
            ims = [f for _, f in sorted(enumerate(ims), key=lambda t: ('poster' not in t[1].lower() and q['q'].replace(' ', '_').lower() not in t[1].lower(), t[0]))]
            for f in ims[:1]:
                ii = requests.get('https://en.wikipedia.org/w/api.php', headers=UA, timeout=40, params={
                    'action': 'query', 'format': 'json', 'titles': 'File:' + f, 'prop': 'imageinfo', 'iiprop': 'url'}).json()
                for pg in ii['query']['pages'].values():
                    u = pg['imageinfo'][0]['url']
                    meta = {'title': 'File:' + f, 'author': q.get('credit', 'rights holder'), 'licence': 'non-free (credited)',
                            'url': 'https://en.wikipedia.org/wiki/File:' + f, 'query': q['q']}
                    save_img(requests.get(u, headers=UA, timeout=60).content, f'ew{n:03d}', meta); n += 1
            print(q['q'], kind, 'done'); continue
        if kind == 'commons_category':      # category members: no search engine involved (works when search is "too busy")
            r = requests.get('https://commons.wikimedia.org/w/api.php', headers=UA, timeout=40, params={
                'action': 'query', 'format': 'json', 'generator': 'categorymembers', 'gcmtitle': 'Category:' + q['q'], 'gcmtype': 'file',
                'gcmlimit': 60, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size|mime', 'iiurlwidth': 1600}).json()
            if 'error' in r: print('commons error', r['error'])
            for p in r.get('query', {}).get('pages', {}).values():
                if got >= nmax: break
                ii = p['imageinfo'][0]; md = ii.get('extmetadata', {})
                if not ii.get('mime', '').startswith('image/') or ii.get('width', 0) < 900: continue
                lic = strip(md.get('LicenseShortName', {}).get('value')); author = strip(md.get('Artist', {}).get('value'))[:80]
                if not OK.match(lic) or ii['descriptionurl'] in seen: continue
                meta = {'title': p['title'], 'author': author, 'licence': lic, 'url': ii['descriptionurl'], 'query': q['q']}
                save_img(requests.get(ii.get('thumburl') or ii['url'], headers=UA, timeout=60).content, f'cc{n:03d}', meta)
                seen.add(ii['descriptionurl']); n += 1; got += 1
            time.sleep(2)
        elif kind.startswith('commons'):
            ft = 'bitmap' if kind == 'commons_image' else 'video'
            for attempt in range(4):
                rr = requests.get('https://commons.wikimedia.org/w/api.php', headers=UA, timeout=40, params={
                    'action': 'query', 'format': 'json', 'generator': 'search', 'gsrsearch': q['q'] + f' filetype:{ft}', 'gsrnamespace': 6,
                    'gsrlimit': 40, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size', 'iiurlwidth': 1600})
                if rr.status_code == 200 and rr.text.startswith('{') and 'too-busy' not in rr.text: break
                print('commons', rr.status_code, rr.text[:120].replace('\n', ' ')); time.sleep(20 * (attempt + 1))
            r = rr.json() if rr.text.startswith('{') else {}
            if 'error' in r: print('commons error', r['error'])
            time.sleep(3)
            for p in sorted(r.get('query', {}).get('pages', {}).values(), key=lambda p: p.get('index', 0)):
                if got >= nmax: break
                ii = p['imageinfo'][0]; md = ii.get('extmetadata', {})
                lic = strip(md.get('LicenseShortName', {}).get('value')); author = strip(md.get('Artist', {}).get('value'))[:80]
                if not OK.match(lic) or ii['descriptionurl'] in seen: continue
                meta = {'title': p['title'], 'author': author, 'licence': lic, 'url': ii['descriptionurl'], 'query': q['q']}
                key = f"{'cv' if ft == 'video' else 'ci'}{n:03d}"
                if ft == 'bitmap':
                    if ii.get('width', 0) < 900: continue
                    save_img(requests.get(ii.get('thumburl') or ii['url'], headers=UA, timeout=60).content, key, meta)
                else: save_vid(ii['url'], key, meta)
                seen.add(ii['descriptionurl']); n += 1; got += 1
        elif kind == 'openverse_image':
            rr = requests.get('https://api.openverse.org/v1/images/', headers=UA, timeout=40, params={'q': q['q'], 'license': 'cc0,by,by-sa,pdm', 'page_size': 20})
            if rr.status_code != 200: print('openverse', rr.status_code, rr.text[:120])
            for v in (rr.json().get('results', []) if rr.status_code == 200 else []):
                if got >= nmax: break
                if v.get('foreign_landing_url') in seen or (v.get('width') or 0) < 900: continue
                lic = ('CC0' if v['license'] == 'cc0' else 'Public domain' if v['license'] == 'pdm' else f"CC {v['license'].upper()} {v.get('license_version') or ''}").strip()
                meta = {'title': v.get('title') or 'untitled', 'author': v.get('creator') or '', 'licence': lic, 'url': v.get('foreign_landing_url'), 'query': q['q'], 'source': v.get('source')}
                try: save_img(requests.get(v['url'], headers=UA, timeout=60).content, f'ov{n:03d}', meta)
                except Exception as ex: print('ov fail', ex); continue
                seen.add(v.get('foreign_landing_url')); n += 1; got += 1
        elif kind.startswith('pexels'):
            if not PK: print('no PEXELS_API_KEY: skipped', q['q']); continue
            vid = kind == 'pexels_video'
            r = requests.get('https://api.pexels.com/' + ('videos/search' if vid else 'v1/search'), headers={'Authorization': PK}, timeout=40,
                             params={'query': q['q'], 'per_page': 30, 'orientation': 'portrait' if q.get('portrait') else None}).json()
            for v in r.get('videos' if vid else 'photos', []):
                if got >= nmax: break
                if v['url'] in seen: continue
                meta = {'title': f"Pexels {'video' if vid else 'photo'} {v['id']}", 'author': (v.get('user') or {}).get('name', v.get('photographer', '')),
                        'licence': 'Pexels licence', 'url': v['url'], 'query': q['q']}
                key = f"{'pv' if vid else 'pp'}{n:03d}"
                if vid:
                    fs = sorted([f for f in v['video_files'] if (f.get('width') or 0) <= 1920], key=lambda f: f.get('width') or 0)
                    if not fs: continue
                    save_vid(fs[-1]['link'], key, meta)
                else: save_img(requests.get(v['src']['large2x'], timeout=60).content, key, meta)
                seen.add(v['url']); n += 1; got += 1
        elif kind.startswith('pixabay'):
            if not XK: print('no PIXABAY_API_KEY: skipped', q['q']); continue
            vid = kind == 'pixabay_video'
            r = requests.get('https://pixabay.com/api/' + ('videos/' if vid else ''), timeout=40,
                             params={'key': XK, 'q': q['q'], 'per_page': 30, 'safesearch': 'true'}).json()
            for v in r.get('hits', []):
                if got >= nmax: break
                if v['pageURL'] in seen: continue
                meta = {'title': f"Pixabay {'video' if vid else 'photo'} {v['id']}", 'author': v.get('user', ''),
                        'licence': 'Pixabay licence', 'url': v['pageURL'], 'query': q['q']}
                key = f"{'xv' if vid else 'xp'}{n:03d}"
                if vid:
                    vs = v.get('videos', {}); f = vs.get('large') or vs.get('medium') or {}
                    if not f.get('url'): f = vs.get('medium') or {}
                    if not f.get('url'): continue
                    save_vid(f['url'], key, meta)
                else: save_img(requests.get(v.get('largeImageURL') or v['webformatURL'], timeout=60).content, key, meta)
                seen.add(v['pageURL']); n += 1; got += 1
        print(q['q'], kind, 'got', got)
    except Exception as e: print('ERR', q['q'], e)
    json.dump(idx, open(out / 'index.json', 'w'), indent=1, ensure_ascii=False)

# contact sheets (images; videos as their middle frame), 12 per sheet, labelled
thumbs = []
for e in idx:
    p = out / e['file']
    try:
        if p.suffix == '.mp4':
            fr = out / (p.stem + '_mid.jpg'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '3', '-i', str(p), '-frames:v', '1', str(fr)])
            im = Image.open(fr)
        else: im = Image.open(p)
        im = im.convert('RGB'); im.thumbnail((360, 360)); c = Image.new('RGB', (370, 400), 'white'); c.paste(im, (5, 5))
        ImageDraw.Draw(c).text((8, 372), f"{e['key']} {e['licence'][:18]}", fill='black'); thumbs.append(c)
    except Exception as ex: print('thumb', e['file'], ex)
for s in range(0, len(thumbs), 12):
    sh = Image.new('RGB', (370 * 4, 400 * 3), 'white')
    for k, t in enumerate(thumbs[s:s + 12]): sh.paste(t, ((k % 4) * 370, (k // 4) * 400))
    sh.save(out / f'sheet_{s // 12 + 1}.jpg', quality=85)
print('scout ok', len(idx), 'files')
