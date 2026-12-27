"""downloads the open-source fonts (Fontsource, OFL licence) and turns them into .ttf"""
import io,os,tarfile,urllib.request
from fontTools.ttLib import TTFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/fonts/';os.makedirs(R,exist_ok=True)
F={'archivo-black@5.3.1':['400'],'bangers@5.3.1':['400'],'barlow-condensed@5.3.1':['600','800','900'],'inter@5.3.2':['600','800'],'jetbrains-mono@5.3.1':['600']}
for k,ws in F.items():
    n,v=k.split('@');need=[f'{n}-latin-{w}-normal' for w in ws]
    if all(os.path.exists(R+x+'.ttf') for x in need):continue
    t=tarfile.open(fileobj=io.BytesIO(urllib.request.urlopen(f'https://registry.npmjs.org/@fontsource/{n}/-/{n}-{v}.tgz').read()))
    for x in need:
        f=TTFont(io.BytesIO(t.extractfile(f'package/files/{x}.woff').read()));f.flavor=None;f.save(R+x+'.ttf');print(x)
