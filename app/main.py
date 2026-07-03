from fastapi import FastAPI,UploadFile,File
import shutil,os
from app.audio_utils import convert_to_wav
from app.transcriber import transcribe
app=FastAPI();os.makedirs('uploads',exist_ok=True)
@app.post('/transcribe')
async def t(file:UploadFile=File(...)):
 p=os.path.join('uploads',file.filename)
 with open(p,'wb') as b: shutil.copyfileobj(file.file,b)
 return transcribe(convert_to_wav(p))
