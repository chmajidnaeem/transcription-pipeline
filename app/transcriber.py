from faster_whisper import WhisperModel
model=WhisperModel('base',device='cpu',compute_type='int8')
def transcribe(audio_path):
 segs,info=model.transcribe(audio_path);res=[];txt='';
 
 for s in segs: res.append({'start':round(s.start,2),'end':round(s.end,2),'text':s.text.strip()}); txt+=s.text+' ';
 return {'language':info.language,'text':txt.strip(),'segments':res}
