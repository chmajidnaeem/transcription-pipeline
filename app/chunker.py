from pydub import AudioSegment
import os

def split_audio(fp,chunk_ms=60000):
 a=AudioSegment.from_wav(fp);os.makedirs('chunks',exist_ok=True);r=[]

 for i in range(0,len(a),chunk_ms):
  f=f'chunks/chunk_{i}.wav';a[i:i+chunk_ms].export(f,format='wav');r.append((f,i/1000));
 return r
