"""draws the picture shown on the TV in the stewards' room (it is a frame of the film itself)"""
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[ROOT+'/'+d for d in('eng','acts','timing')]
import cv2,film;sys.modules['film']=film
film.load(None);im=film.frame(606.0,film.R3(2),False)[60:1020,:,:3];cv2.imwrite(ROOT+'/data/replay.png',cv2.resize(im,(1024,512),interpolation=cv2.INTER_AREA));print('data/replay.png')
