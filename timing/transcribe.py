"""step 1: word times from the voiceover (needs openai-whisper and your own vo.wav)"""
import os;os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import whisper,json
m=whisper.load_model('small.en');r=m.transcribe('vo.wav',word_timestamps=True,language='en',fp16=False,condition_on_previous_text=False)
json.dump([[w['word'].strip(),round(float(w['start']),2),round(float(w['end']),2)] for s in r['segments'] for w in s['words']],open('data/words_final_raw.json','w'));print('DONE')
