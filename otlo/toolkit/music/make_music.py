"""OTLO music library (6 Dec 2026): original instrumental beds generated with Google's Lyria RealTime model through the
Gemini API (key: GEMINI_API_KEY). Usage: make_music.py <dir>  where <dir>/music.json = {"tracks":[{"name","prompt",
"bpm","seconds"}]}; writes <dir>/<name>.wav (48 kHz stereo) and <dir>/music_log.txt. Skips tracks that already exist."""
import asyncio, json, os, sys, wave, pathlib, traceback

async def one(client, types, tr, out):
    pcm = bytearray(); need = int(tr.get("seconds", 75) * 48000 * 2 * 2)
    async with client.aio.live.music.connect(model="models/lyria-realtime-exp") as s:
        await s.set_weighted_prompts(prompts=[types.WeightedPrompt(text=tr["prompt"], weight=1.0)])
        await s.set_music_generation_config(config=types.LiveMusicGenerationConfig(bpm=int(tr.get("bpm", 96)), temperature=1.0, guidance=4.0))
        await s.play()
        async for msg in s.receive():
            sc = getattr(msg, "server_content", None)
            if sc and getattr(sc, "audio_chunks", None):
                for ch in sc.audio_chunks: pcm += ch.data
            if len(pcm) >= need: break
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes(bytes(pcm[:need]))

def main():
    d = pathlib.Path(sys.argv[1]); cfg = json.loads((d / "music.json").read_text()); log = open(d / "music_log.txt", "a")
    from google import genai
    from google.genai import types
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"], http_options={"api_version": "v1alpha"})
    for tr in cfg["tracks"]:
        out = d / f"{tr['name']}.wav"
        if out.exists(): continue
        try:
            asyncio.run(asyncio.wait_for(one(client, types, tr, out), timeout=tr.get("seconds", 75) * 4 + 60))
            print("OK", tr["name"], out.stat().st_size, file=log, flush=True)
        except Exception as e:
            print("FAIL", tr["name"], repr(e)[:400], file=log, flush=True); traceback.print_exc()
main()
