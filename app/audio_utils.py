import subprocess

def convert_to_wav(input_file):
 out=input_file.rsplit('.',1)[0]+'.wav'; subprocess.run(['ffmpeg','-y','-i',input_file,'-ar','16000','-ac','1',out],check=True); return out
