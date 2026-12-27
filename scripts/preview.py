"""quick look: preview.py 12 95.5 604  ->  out/preview.jpg with one picture per time (seconds)"""
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[ROOT+'/'+d for d in('eng','acts','timing')]
os.makedirs(ROOT+'/out',exist_ok=True)
import film;sys.modules['film']=film
film.load(None);T=[float(x) for x in sys.argv[1:]] or [12,95.5,250,404,520,604];film.sheet(T,ROOT+'/out/preview.jpg',cols=3)
