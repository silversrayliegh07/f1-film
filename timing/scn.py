"""reads the scene list (start, end, class name) straight out of the act files"""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re,glob
S=[]
for f in sorted(glob.glob(ROOT+'/acts/act*.py')):
    L=open(f,encoding='utf8').read().split('\n')
    for i,l in enumerate(L):
        m=re.match(r'@scene\((-?[\d.]+),([\d.]+)',l)
        if m:S.append((float(m[1]),float(m[2]),re.match(r'class (\w+)',L[i+1])[1]))
S.sort()
