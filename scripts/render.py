"""renders the long video in 30 s pieces into out/.
run "render.py 0" and "render.py 1" together to use two CPU cores (one starts at the front, one at the back)"""
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[ROOT+'/'+d for d in('eng','acts','timing')]
os.chdir(ROOT);os.makedirs('out',exist_ok=True)
import subprocess,time
END=703.2;S=30
jobs=[int(x) for x in sys.argv[2:]] or list(range(0,30))
w=int(sys.argv[1]) if len(sys.argv)>1 else 0
def lock(i):
    try:os.close(os.open(f'out/{i:02d}.lock',os.O_CREAT|os.O_EXCL));return True
    except FileExistsError:return False
for i in (jobs if w==0 else jobs[::-1]):
    a,b=i*S,min(END,(i+1)*S)
    if a>=END or os.path.exists(f'out/{i:02d}.mp4') or not lock(i):continue
    t=time.time()
    with open(f'out/{i:02d}.log','w') as f:rc=subprocess.call([sys.executable,'eng/film.py','render','all',str(a),str(b),f'out/{i:02d}.mp4'],stdout=f,stderr=f)
    os.remove(f'out/{i:02d}.lock');print(i,rc,round(time.time()-t),flush=True)
print('WORKER DONE',w,flush=True)
