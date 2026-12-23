import json,subprocess,re,sys,pathlib,html
from PIL import Image, ImageDraw
d=pathlib.Path(sys.argv[1]).resolve()
# 1 cover burned into frame 1 (replace frame 0)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(d/'reel.mp4'),'-loop','1','-framerate','30','-i',str(d/'thumb.png'),'-filter_complex',
 "[1:v]scale=1080:1920,format=yuv420p[t];[0:v][t]overlay=0:0:enable='eq(n,0)':shortest=1[v]",
 '-map','[v]','-map','0:a','-c:v','libx264','-preset','medium','-crf','20','-maxrate','8M','-bufsize','16M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','copy','-movflags','+faststart',str(d/'reel_cov.mp4')],check=True)
(d/'reel_cov.mp4').replace(d/'reel.mp4')
# 2 contact_safezones
L=json.load(open(d/'qa_v6.json'))['lines']; ims=[]
for l in L:
    m=(l['s']+l['e'])/2; p=d/'_q.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{m:.2f}','-i',str(d/'reel.mp4'),'-frames:v','1','-vf','scale=270:480',str(p)],check=True); ims.append(Image.open(p).copy())
c=Image.new('RGB',(270*len(ims),480)); [c.paste(im,(i*270,0)) for i,im in enumerate(ims)]
ov=c.convert('RGBA'); lay=Image.new('RGBA',ov.size,(0,0,0,0)); dr=ImageDraw.Draw(lay); f=270/1080
for i in range(len(ims)):
    x0=i*270; dr.rectangle([x0,int(1480*f),x0+270,480],fill=(255,0,0,70)); dr.rectangle([x0+int(912*f),int(1000*f),x0+270,480],fill=(255,0,0,70)); dr.rectangle([x0,int(240*f),x0+269,int(1680*f)],outline=(0,120,255,255),width=2)
Image.alpha_composite(ov,lay).convert('RGB').save(d/'contact_safezones.jpg'); (d/'_q.jpg').unlink()
# 3 text inventory
def texts(fn):
    s=(d/fn).read_text(); s=re.sub(r'<!--.*?-->','',s,flags=re.S); s=re.sub(r'<style.*?</style>|<script.*?</script>','',s,flags=re.S)
    s=re.sub(r'<!--STYLE-->.*?<!--/STYLE-->|<!--BUILD-->.*?<!--/BUILD-->','',(d/fn).read_text(),flags=re.S); s=re.sub(r'<!--.*?-->','',s,flags=re.S); s=re.sub(r'<style.*?</style>','',s,flags=re.S)
    return [html.unescape(t.strip()) for t in re.findall(r'>([^<>]+)<',s) if t.strip()]
S=json.load(open(d/'script.json'))
out=['== comp.html']+texts('comp.html')+['== cover.html']+texts('cover.html')+['== subtitles']+[l['gu']+' | '+' '.join(l['en']) for l in S['lines']]+['== end card','ઓટલો · GUJARAT\'S STORIES · @OTLO.GUJARAT · 📖 પૂરી વાત કેપ્શનમાં · Full story in the caption']
(d/'text_inventory.txt').write_text('\n'.join(out)+'\n'); print('\n'.join(out))
