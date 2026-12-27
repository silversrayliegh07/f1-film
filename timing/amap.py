"""matches the words of the first voiceover to the words of the final one"""
import os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/data/"
import json,re,difflib,sys
O=json.load(open(D+'words_first.json'));N=json.load(open(D+'words_final_raw.json'))
n=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
a=[n(w[0]) for w in O];b=[n(w[0]) for w in N]
A=[(O[i+k][1],N[j+k][1],O[i+k][0]) for i,j,L in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks() for k in range(L) if L>=2]
