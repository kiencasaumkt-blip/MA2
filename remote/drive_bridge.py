"""Drive for desktop handoff. Works only inside the paired private sync root."""
import json,sys,os,re,shutil,uuid
from pathlib import Path
from images import requests,need,read,digest
def send(f,b):
 f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():
  need(f.read_bytes()==b,'Conflict: '+str(f));return
 t=f.with_suffix('.'+uuid.uuid4().hex+'.part')
 t.write_bytes(b);t.rename(f)
def dump(f,d):send(f,json.dumps(d,ensure_ascii=False,indent=2).encode())
def exchange(j,root,op):
 root=root.resolve(strict=True)
 pairing=read(root/'MA2_DRIVE.json')
 need(pairing.get('folder_id') and pairing.get('nonce'),'Drive pairing missing')
 d=read(j/'ma2.json');job=d['job'];rev='r%02d'%d['rev']
 need(job==j.name and re.fullmatch('[a-zA-Z0-9_-]{1,68}',job),'Bad job')
 need(d['status']=='WAITING_FOR_MUSE_IMAGES','Wrong state')
 sig,items=requests(j,job,rev)
 need(sig==d['request_sha256'],'Changed request')
 target=root/job/rev/sig
 need(target.resolve().is_relative_to(root),'Path outside sync')
 send(target/'image_requests.json',(j/'image_requests.json').read_bytes())
 if op=='publish':return str(target)
 need(op=='receive','Use publish or receive')
 marker=read(target/'READY.json')
 for k,v in [('job',job),('revision',rev),('request_sha256',sig),('root_id',pairing['folder_id'])]:
  need(marker[k]==v,'Wrong '+k)
 need(marker['folder_id'] and marker['assets'],'Missing Drive folder or assets')
 receipt=dict(job=job,revision=rev,request_sha256=sig,folder_id=marker['folder_id'],assets={})
 paths=[];seen=set()
 from PIL import Image
 for row in marker['assets']:
  key=row['id'];a=items.pop(key.lower(),None)
  need(a and key==a['id'] and row['drive_id'] and row['drive_id'] not in seen,'Duplicate/unexpected image')
  seen.add(row['drive_id'])
  f=target/'accepted'/(key+'.png')
  need(f.resolve().is_relative_to(target.resolve()) and f.stat().st_size==row['bytes'],'Missing/incomplete '+key)
  with Image.open(f) as im:
   need(im.format=='PNG','Not PNG');im.verify()
  sha=digest(f)
  if row.get('sha256'):need(row['sha256']==sha,'Wrong hash '+key)
  receipt['assets'][key]=dict(drive_id=row['drive_id'],sha256=sha)
  paths.append((f,j/'drive-inbox'/sig/f.name,sha))
 need(not items,'Missing image IDs')
 for src,dst,sha in paths:
  send(dst,src.read_bytes());need(digest(dst)==sha,'Transfer error')
 dump(j/'drive-inbox'/sig/'receipt.json',receipt)
 dump(target/'RECEIVED.json',receipt)
 return str(j/'drive-inbox'/sig)
if __name__=='__main__':
 op,folder=sys.argv[1:]
 print(exchange(Path.cwd(),Path(folder),op))
