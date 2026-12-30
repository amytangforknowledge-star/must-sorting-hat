"""Run from this directory with Python 3.9+."""
from pathlib import Path
import base64,json,subprocess,sys,zipfile
subprocess.run([sys.executable,'build.py'],check=True)
out=Path(sys.argv[1] if len(sys.argv)>1 else 'dist')
out.mkdir(parents=True,exist_ok=True)
assets=sorted(Path('assets').glob('*.png'))
assert {p.stem for p in assets}=={f'{n:02}{c}' for n in range(1,13) for c in 'AB'} | {'hidden-general','hidden-intl'}
with zipfile.ZipFile(out/'MUST-Web.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in [Path('index.html'),*assets]:z.write(p)
art={p.stem:'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode() for p in assets}
for name,target in [('index','MUST-Offline'),('editor','MUST-Editor')]:
 s=Path(name+'.html').read_text(encoding='utf-8')
 assert s.count('const embeddedArt={}')>=1
 data=json.dumps(art,separators=(',',':'))
 if name=='editor':data=json.dumps(data)[1:-1]
 s=s.replace('const embeddedArt={}', 'const embeddedArt='+data,1)
 (out/(target+'.html')).write_text(s,encoding='utf-8')
