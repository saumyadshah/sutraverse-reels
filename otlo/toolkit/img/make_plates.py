"""Painted background plates for OTLO's Illustrated treatment (Studio 3.0, 25 Dec 2026).
Reads <dir>/plates.json: {"style": "...", "plates": [{"id": "...", "prompt": "..."}]} and writes <dir>/img/plate_<id>.png.
Gemini image models (Nano Banana) are tried in order; the first that answers wins. Skips plates that already exist.
Every prompt gets the empty-environment clause, so people, animals, vehicles and text are never painted in:
characters are drawn in code on top. A log of every attempt goes to <dir>/img/plates_log.txt."""
import json, os, sys, time, pathlib
from google import genai
from google.genai import types
wd = pathlib.Path(sys.argv[1]); cfg = json.load(open(wd / 'plates.json')); out = wd / 'img'; out.mkdir(exist_ok=True)
EMPTY = ("Completely empty environment, no people, no human figures, no silhouettes, no creatures, no animals, no vehicles, "
         "no text, no letters, no logos, no watermark.")
MODELS = cfg.get('models', ['gemini-2.5-flash-image', 'gemini-2.5-flash-image-preview', 'gemini-3-pro-image-preview', 'gemini-2.0-flash-preview-image-generation'])
client = genai.Client(api_key=os.environ['GEMINI_API_KEY'])
log = open(out / 'plates_log.txt', 'a')
for p in cfg['plates']:
    dst = out / f"plate_{p['id']}.png"
    if dst.exists(): continue
    prompt = f"{p['prompt']} {cfg.get('style', '')} Vertical 9:16 composition. {EMPTY}"
    done = False
    for m in MODELS:
        for attempt in range(2):
            try:
                kw = dict(response_modalities=['IMAGE', 'TEXT'])
                try: kw['image_config'] = types.ImageConfig(aspect_ratio='9:16')
                except Exception: pass
                r = client.models.generate_content(model=m, contents=prompt, config=types.GenerateContentConfig(**kw))
                for part in r.candidates[0].content.parts:
                    if getattr(part, 'inline_data', None) and part.inline_data.data:
                        dst.write_bytes(part.inline_data.data); done = True; break
                log.write(f"{p['id']} {m} {'OK' if done else 'no image'}\n"); log.flush()
                if done: break
            except Exception as e:
                log.write(f"{p['id']} {m} ERR {str(e)[:300]}\n"); log.flush(); time.sleep(4)
                if '429' in str(e) or 'RESOURCE_EXHAUSTED' in str(e) or 'not found' in str(e).lower() or '404' in str(e): break
        if done: break
    print(p['id'], 'ok' if done else 'FAILED')
