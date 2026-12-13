import json,urllib.request,statistics,time,os,tempfile
from pathlib import Path
root=Path(os.environ['RADIOIQ_DX_OUTPUT'])
root.mkdir(parents=True,exist_ok=True)
def save(name,data):
 fd,p=tempfile.mkstemp(dir=root)
 with os.fdopen(fd,'w') as f: json.dump(data,f,separators=(',',':'))
 os.chmod(p,0o644); os.replace(p,root/name)
with urllib.request.urlopen(os.environ['RADIOIQ_SPECTRUM_URL'],timeout=4) as r:d=json.load(r)
assert d['capture_ok'] and d['cat_ok']
b=d['spectrum_hi']; n=len(b); assert n==4096 and all(0<=v<=255 for v in b)
c=d['center_hz']; span=d['sample_rate']; now=time.time()
try: old=json.loads((root/'waterfall-raw.json').read_text())['frames']
except Exception: old=[]
frames=[f for f in old if f['center_hz']==c and f['sample_rate']==span and now-f['timestamp']<=60 and f['sequence']!=d['sequence']]
frames.append(dict(timestamp=now,center_hz=c,sample_rate=span,sequence=d['sequence'],bins=b))
frames=frames[-60:]
save('waterfall-raw.json',dict(units='uncalibrated display intensity 0-255',frames=frames))
floor=statistics.median(b); mad=statistics.median(abs(v-floor) for v in b); threshold=max(8,floor+4*max(1,mad))
peaks=[]; step=span/n
for a in range(205,n-205,16):
 z=min(a+16,n-205)
 if abs((a+z)/2-n/2)*step<150:continue
 hits=sum(sum(v>=threshold for v in f['bins'][a:z])>=3 for f in frames)
 if hits:
  peak=max(max(f['bins'][a:z]) for f in frames)
  peaks.append(dict(frequency_hz=round(c+((a+z)/2-n/2)*step),peak_intensity=peak,frames_detected=hits,classification='unconfirmed weak RF candidate'))
peaks.sort(key=lambda p:(p['frames_detected'],p['peak_intensity']),reverse=True)
save('dx-sensitive.json',dict(updated=now,center_hz=c,sample_rate=span,threshold=threshold,noise_floor=floor,frames=len(frames),candidates=peaks[:30],calibrated=False))
