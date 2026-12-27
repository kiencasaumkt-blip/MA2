from pathlib import Path as P
import hashlib,json,os,shutil,subprocess as sp,sys,venv,zipfile
BASE=P(__file__).resolve().parents[1]
ROOT=P(os.environ.get('LOCALAPPDATA',str(P.home())))/'MA2-muse'
NAME='animation-affiliate-6-3'
SKILL=ROOT/'renderer'/'.agents'/'skills'/NAME
PY=ROOT/'env'/'Scripts'/'python.exe'
REV='7936080b41163874f38610f46f438e2c0757f9fd'
def run(*args,**kw):sp.run([str(x) for x in args],check=True,**kw)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def settings():
 return dict(os.environ,HF_HOME=str(ROOT/'hf'),HF_HUB_CACHE=str(ROOT/'hf'/'hub'),HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1')
def install():
 if sys.version_info[:2]!=(3,12):raise RuntimeError('Use Python 3.12 x64')
 for key in ('node','npm','ffmpeg','ffprobe'):
  if not shutil.which(key):raise RuntimeError('Missing '+key)
 manifest=json.loads((BASE/'manifest.json').read_text('utf8'))
 for rel,item in manifest['files'].items():
  f=BASE/rel
  if rel.startswith('VoxCPM2/model/') and not f.exists():
   old=ROOT.parent/'MA2'/'hf'/'hub'/'models--openbmb--VoxCPM2'/'snapshots'/REV/f.name
   if old.is_file() and old.stat().st_size==item['bytes'] and sha(old)==item['sha256']:
    f.parent.mkdir(parents=True,exist_ok=True)
    try:os.link(old,f)
    except OSError:shutil.copyfile(old,f)
  if rel.startswith('VoxCPM2/model/') and not f.exists():
   from urllib.request import urlopen,Request
   f.parent.mkdir(parents=True,exist_ok=True)
   tmp=f.with_name(f.name+'.part')
   pos=tmp.stat().st_size if tmp.exists() else 0
   if pos>=item['bytes']:pos=0
   url='https://huggingface.co/openbmb/VoxCPM2/resolve/'+REV+'/'+f.name
   print('Downloading',f.name,flush=True)
   with urlopen(Request(url,headers={'Range':f'bytes={pos}-'} if pos else {}),timeout=180) as resp:
    with tmp.open('ab' if pos and resp.status==206 else 'wb') as out:shutil.copyfileobj(resp,out,1024*1024)
   if tmp.stat().st_size!=item['bytes'] or sha(tmp)!=item['sha256']:raise ValueError('Download verification failed: '+rel)
   tmp.replace(f)
  if not f.is_file() or f.stat().st_size!=item['bytes'] or sha(f)!=item['sha256']:raise ValueError('Missing or changed file: '+rel)
 ROOT.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(BASE/'Animation Affiliate 6.3.zip') as z:
  for n in z.namelist():
   if not n.startswith(NAME+'/'):continue
   dest=SKILL.parent/n
   if not dest.resolve().is_relative_to(SKILL.resolve()):raise ValueError(n)
   if dest.is_file() and dest.read_bytes()!=z.read(n):raise RuntimeError('Existing skill differs. Keep a backup and select a clean renderer workspace: '+str(dest))
   if not dest.exists():z.extract(n,SKILL.parent)
 snapshot=ROOT/'hf'/'hub'/'models--openbmb--VoxCPM2'/'snapshots'/REV
 snapshot.mkdir(parents=True,exist_ok=True)
 for f in (BASE/'VoxCPM2/model').iterdir():
  dest=snapshot/f.name
  if dest.exists():
   if not dest.samefile(f) and sha(dest)!=manifest['files']['VoxCPM2/model/'+f.name]['sha256']:raise ValueError('Cache conflict: '+f.name)
  else:
   try:os.link(f,dest)
   except OSError:shutil.copy2(f,dest)
 if not PY.is_file():venv.create(ROOT/'env',with_pip=True)
 pip=[PY,'-m','pip','install','--disable-pip-version-check']
 run(*pip,'torch==2.11.0','torchaudio==2.11.0','--index-url','https://download.pytorch.org/whl/cpu')
 run(*pip,BASE/'VoxCPM2/vendor/voxcpm-2.0.3-py3-none-any.whl','transformers==4.57.6','praat-parselmouth==0.4.7','numpy','soundfile','pillow','playwright','faster-whisper')
 run(PY,'-c',"from huggingface_hub import snapshot_download;snapshot_download('Systran/faster-whisper-small',allow_patterns=['*.json','*.txt','model.bin'])",env=dict(settings(),HF_HUB_OFFLINE='0',TRANSFORMERS_OFFLINE='0'))
 run(PY,'-c',"import voxcpm,torch,torchaudio,parselmouth,playwright,numpy,soundfile,faster_whisper;from huggingface_hub import snapshot_download;print(snapshot_download('openbmb/VoxCPM2',revision='"+REV+"',local_files_only=True))",env=settings())
 run(PY,SKILL/'scripts/setup.py',ROOT/'engine','--prepare')
 run(ROOT/'engine/node_modules/.bin/seek2mp4.cmd','setup','--json')
 (ROOT/'renderer/AGENTS.md').write_text((BASE/'remote/AGENTS.md').read_text('utf-8-sig'),'utf8')
 shutil.copyfile(BASE/'remote/drive_bridge.py',ROOT/'drive_bridge.py')
 shutil.copyfile(BASE/'remote/images.py',ROOT/'images.py')
 shutil.copyfile(BASE/'remote/job.py',ROOT/'job.py')
 shutil.copyfile(BASE/'remote/setup.py',ROOT/'setup.py')
 print('Engine installed. Check fonts, connection and MUSE trong chính chat separately.',SKILL,ROOT,sep='\n')
if __name__=='__main__':install()
