"""joins the pieces in out/ and adds snd/mix.wav if it is there -> out/video.mp4"""
import glob,os,subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F=sorted(glob.glob('out/[0-9][0-9].mp4'))
with open('out/list.txt','w') as f:f.writelines(f"file '{os.path.basename(x)}'\n" for x in F)
snd=['-i','snd/mix.wav','-map','0:v','-map','1:a','-c:a','aac','-b:a','192k'] if os.path.exists('snd/mix.wav') else []
subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','out/list.txt',*snd,'-c:v','libx264','-preset','medium','-tune','animation','-crf','24','-movflags','+faststart','out/video.mp4'])
print(len(F),'pieces -> out/video.mp4')
