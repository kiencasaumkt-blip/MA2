"""MA2 2.0 (muse): local handoff. No provider calls."""
from pathlib import Path
import json,re,hashlib
def need(ok,msg):
 if not ok: raise ValueError(msg)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text('utf-8-sig'))
def requests(j,job,rev):
 f=j/'image_requests.json'
 d=read(f)
 need(d['job']==job and d['revision']==rev,'Wrong job/revision')
 need(d['voice_sha256']==digest(j/'audio/voice.wav'),'Voice changed')
 ids={}
 for a in d['assets']:
  k=a['id']
  need(re.fullmatch('[A-Za-z0-9_-]{1,64}',k) and k.lower() not in ids,'ID duplicate/unsafe')
  need(all(str(a.get(x) or '').strip() for x in ['role','prompt','beat','anchor','reference']),'Need role, prompt, beat, anchor, reference')
  need(type(a['alpha']) is bool and all(type(a[x]) is int and 0<a[x]<=16384 for x in ('width','height')),'Invalid dimensions')
  ids[k.lower()]=a
 need(ids,'Empty request')
 return digest(f),ids
def verify(j,job,rev):
 from PIL import Image
 sha,ids=requests(j,job,rev)
 m=read(j/'image_manifest.json')
 need(m['job']==job and m['revision']==rev and m['request_sha256']==sha,'Wrong manifest')
 receipt=read(j/'drive-inbox'/sha/'receipt.json')
 need(receipt['job']==job and receipt['revision']==rev and receipt['request_sha256']==sha and receipt['folder_id'],'Drive receipt required')
 for row in m['assets']:
  k=row['id'];a=ids.pop(k.lower(),None)
  need(a and a['id']==k,'Unknown or repeated image '+k)
  need(row['origin'] in ['MUSE_CHAT','MUSE_LIBRARY','APPROVED_ORIGINAL'] and row['qc'] is True and row['source'] and row['rights'],'Missing provenance/QC '+k)
  src=receipt['assets'][k]
  need(src['drive_id']==row['source'] and digest(j/'drive-inbox'/sha/(k+'.png'))==src['sha256'],'Drive source changed')
  f=j/'media'/(k+'.png')
  need(f.resolve().parent==(j/'media').resolve() and f.is_file() and digest(f)==row['sha256'],'Missing/changed '+k)
  with Image.open(f) as im:
   need(im.format=='PNG' and im.size==(a['width'],a['height']),'Wrong size '+k)
   im.load()
   if a['alpha']:
    lo,hi=im.convert('RGBA').getchannel('A').getextrema()
    need(lo<255 and hi>0,'Need transparent cutout '+k)
 need(not ids,'Missing IDs '+str(list(ids)))
 return digest(j/'image_manifest.json')
