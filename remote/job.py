"""MA2 remote runner. No platform login or network publishing."""
import argparse,sys,json,os,datetime as dt,shutil,re,unicodedata,subprocess as sp
from pathlib import Path as P
from setup import ROOT,SKILL,PY,settings,sha
def write(f,row,exclusive=False):
 data=json.dumps(row,ensure_ascii=False,indent=2)
 if exclusive:
  with f.open('x',encoding='utf8') as h:h.write(data)
 else:
  tmp=f.with_suffix('.writing');tmp.write_text(data,'utf8');os.replace(tmp,f)
def read(f):return json.loads(f.read_text('utf-8-sig'))
def now():return dt.datetime.now(dt.timezone.utc).isoformat()
def filename(product,slot):
 name=unicodedata.normalize('NFC',' '.join(product.split()))
 if not name or len(name)>115 or re.search(r'[<>:"/\\|?*\x00-\x1f]',name) or name.endswith('.'):raise ValueError('Check product name')
 m=re.fullmatch(r'([01]?\d|2[0-3])(?:[h:]([0-5]\d)?)?',slot.strip().lower())
 if not m:raise ValueError('Use a time supplied by the user, e.g. 12h or 19h30')
 return name+'-'+str(int(m[1]))+'h'+(m[2] if m[2] not in [None,'00'] else '')+'.mp4'
def main():
 p=argparse.ArgumentParser()
 p.add_argument('op',choices=['init','status','voice','words','request-images','accept-images','render','review','approve'])
 p.add_argument('job');p.add_argument('--product');p.add_argument('--slot');p.add_argument('--ref');p.add_argument('--message');p.add_argument('--reason');p.add_argument('--cpu',action='store_true')
 a=p.parse_args()
 if not re.fullmatch(r'[A-Za-z0-9_-]{1,68}',a.job):p.error('Use a stable ASCII job ID')
 j=ROOT/'renderer'/'jobs'/a.job
 state=j/'ma2.json';scripts=SKILL/'scripts'
 if a.op=='init':
  if state.exists():print(state.read_text('utf8'));return
  if not a.product or not a.slot:p.error('Missing product or time')
  title=filename(a.product,a.slot)
  for n in ('stage','audio','voice','media','refs','qc','delivery','runs'):(j/n).mkdir(parents=True,exist_ok=True)
  for src,dst in [(SKILL/'assets',j/'stage'),(SKILL/'sfx',j/'audio')]:
   for f in src.iterdir():
    if f.is_file() and not (dst/f.name).exists():shutil.copyfile(f,dst/f.name)
  shutil.copyfile(ROOT/'engine/node_modules/gsap/dist/gsap.min.js',j/'stage/gsap.min.js')
  write(state,dict(job=a.job,filename=title,rev=1,status='PREP',approvals=[],updated=now()),True)
  print(j,title);return
 d=read(state)
 if a.op=='status':print(state.read_text('utf8'));return
 rev='r%02d'%d['rev'];folder=j/'runs'/rev
 def mark(status,**changes):
  d.update(changes,status=status,updated=now());write(state,d)
 if a.op=='review':
  if d['status'] not in ('QC_REVIEW','RENDERING') or not a.reason:p.error('Confirm a real fault first. Unknown is not failure.')
  mark('WAIT_APPROVAL',reason=a.reason);return
 if a.op=='approve':
  exact='DUYỆT RENDER LẠI '+a.job+' '+rev
  if d['status']!='WAIT_APPROVAL' or a.message!=exact or not a.ref or any(q['ref']==a.ref for q in d['approvals']):p.error('Need a fresh explicit owner message for this job and failed revision')
  d['approvals'].append(dict(ref=a.ref,failed=rev,at=now()))
  mark('PREP',rev=d['rev']+1,reason='',result=None);return
 import images
 if a.op=='request-images' and d['status'] in ('PREP','WAITING_FOR_MUSE_IMAGES','IMAGES_READY'):
  sig,_=images.requests(j,a.job,rev)
  mark('WAITING_FOR_MUSE_IMAGES',request_sha256=sig)
  print(d['status'],sig);return
 if a.op=='accept-images' and d['status']=='WAITING_FOR_MUSE_IMAGES':
  images.need(images.digest(j/'image_requests.json')==d['request_sha256'],'Resubmit changed request')
  mark('IMAGES_READY',manifest_sha256=images.verify(j,a.job,rev))
  print(d['status']);return
 if a.op=='render':
  if d['status']!='IMAGES_READY':p.error('Need accepted MUSE images first')
  images.need(images.digest(j/'image_requests.json')==d['request_sha256'] and images.verify(j,a.job,rev)==d['manifest_sha256'],'Images changed')
 elif a.op not in ('voice','words') or d['status']!='PREP':p.error('Read status. No duplicate operation allowed.')
 os.chdir(j)
 def run(*args):sp.run(list(map(str,args)),check=True,env=settings())
 def py(file,*args):run(PY,'-B','-X','utf8',scripts/(file+'.py'),*args)
 if a.op=='voice':py('voice','takes.json');return
 if a.op=='words':py('words','audio/voice.wav','words-draft.json');return
 folder.mkdir(exist_ok=False)
 mark('RENDERING',attempt=rev)
 try:
  if (j/'qc/poses').exists():(j/'qc/poses').rename(folder/'previous-poses')
  py('mix');py('plan');py('sync61')
  data=json.loads((j/'stage/data.js').read_text('utf8').split('=',1)[1].strip().rstrip(';'))
  if data.get('sound62',{}).get('music',True) is False or not read(j/'effects.json'):raise ValueError('Expected music and timed effects')
  py('mix','effects');py('inspect_scene')
  n=data['frames'];raw=folder/'picture.mp4';out=folder/d['filename'];master=j/'audio/master.wav'
  run(ROOT/'engine/node_modules/.bin/seek2mp4.cmd','render','stage/index.html','-o',raw,'--width',1080,'--height',1920,'--fps',30,'--duration',n/30,'--seek','custom','--subframes',8,'--shutter',.44,'--atlas','--workers',1,'--preset','fast','--qp',11)
  codec=['-c:v','libx264','-preset','medium'] if a.cpu else ['-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-maxrate','20M']
  run('ffmpeg','-v','error','-n','-i',raw,'-i',master,'-map','0:v:0','-map','1:a:0','-map_metadata','-1','-vf','scale=1080:1920:out_color_matrix=bt709:out_range=tv,setsar=1,format=yuv420p','-fps_mode','cfr','-r',30,'-color_range','tv','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',*codec,'-profile:v','main','-level:v','4.0','-b:v','15M','-c:a','aac','-profile:a','aac_low','-ar',44100,'-ac',2,'-b:a','256k','-af','apad=whole_len='+str(n*1470),'-movflags','+faststart',out)
  sys.path.insert(0,str(scripts))
  from export import verify
  verify(out,n,master)
  py('compare',out);py('audio_check',out)
  run('node',scripts/'type_srt.cjs','stage/data.js',out.with_suffix('.srt'))
  mark('QC_REVIEW',result=dict(path=str(out),bytes=out.stat().st_size,sha256=sha(out),frames=n))
  print(state.read_text('utf8'))
 except BaseException as e:
  mark('WAIT_APPROVAL',reason=type(e).__name__+' - inspect last command in the original thread')
  raise
if __name__=='__main__':main()
