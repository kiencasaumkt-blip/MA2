"""Offline only. No image generation services, credentials or rendering."""
import tempfile,os,sys,subprocess,json
from pathlib import Path as P
from PIL import Image
import images
with tempfile.TemporaryDirectory(dir=P(__file__).resolve().parents[1]) as folder:
 j=P(folder)/'MA2-muse/renderer/jobs/DEMO'
 for sub in ['audio','media','runs']:(j/sub).mkdir(parents=True)
 def write(n,d):(j/n).write_text(json.dumps(d),'utf8')
 def call(cmd,ok=True):
  r=subprocess.run([sys.executable,'-B',str(P(__file__).with_name('job.py')),cmd,'DEMO'],env=dict(os.environ,LOCALAPPDATA=folder),capture_output=True)
  assert (r.returncode==0)==ok,r.stderr
  return r.stdout.decode()
 write('ma2.json',dict(job='DEMO',rev=1,status='PREP',approvals=[]))
 v=j/'audio/voice.wav';v.write_bytes(b'fixture')
 root=P(__file__).resolve().parents[1]/'templates'
 req=images.read(root/'image_requests.json');req['voice_sha256']=images.digest(v)
 write('image_requests.json',req)
 assert 'WAITING_FOR_MUSE_IMAGES' in call('request-images')
 m=images.read(root/'image_manifest.json');m['request_sha256']=images.digest(j/'image_requests.json')
 a=m['assets'][0];a.update(source='fixture',rights='test',qc=True)
 write('image_manifest.json',m);call('accept-images',False)
 f=j/'media/OBJ01.png'
 for size,alpha in [(5,False),(1024,False),(1024,True)]:
  im=Image.new('RGBA',(size,size),'white')
  if alpha:im.putpixel((0,0),(0,0,0,0))
  im.save(f);a['sha256']=images.digest(f);write('image_manifest.json',m)
  if not alpha:call('accept-images',False)
 import drive_bridge as bridge
 rootdir=P(folder)/'Drive';rootdir.mkdir()
 (rootdir/'MA2_DRIVE.json').write_text(json.dumps(dict(folder_id='root',nonce='test')))
 target=P(bridge.exchange(j,rootdir,'publish'))
 call('accept-images',False)
 (target/'accepted').mkdir()
 (target/'accepted/OBJ01.png').write_bytes(f.read_bytes())
 ready=dict(job='DEMO',revision='r01',request_sha256=m['request_sha256'],root_id='root',folder_id='folder',assets=[dict(id='OBJ01',drive_id='fixture',bytes=f.stat().st_size)])
 (target/'READY.json').write_text(json.dumps(ready))
 bridge.exchange(j,rootdir,'receive')
 assert (target/'RECEIVED.json').is_file()
 a['source']='wrong';write('image_manifest.json',m);call('accept-images',False)
 a['source']='fixture'
 for size in (5,1024):
  Image.new('RGBA',(size,size),'white').save(f)
  a['sha256']=images.digest(f);write('image_manifest.json',m);call('accept-images',False)
 f.write_bytes((target/'accepted/OBJ01.png').read_bytes());a['sha256']=images.digest(f)
 m['revision']='r02';write('image_manifest.json',m);call('accept-images',False)
 m['revision']='r01';write('image_manifest.json',m)
 v.write_bytes(b'changed');call('accept-images',False);v.write_bytes(b'fixture')
 assert 'IMAGES_READY' in call('accept-images')
 assert 'IMAGES_READY' in call('status')
 f.write_bytes(b'bad')
 try:images.verify(j,'DEMO','r01')
 except ValueError:pass
 else:raise AssertionError('modified file accepted')
 print('PASS: request, missing file, dimensions, alpha, revision, voice, accept, state, tamper')
