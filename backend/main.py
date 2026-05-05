from fastapi import FastAPI, UploadFile, File
from backend.multimodal import analyze

app = FastAPI()

@app.post("/analyze")
async def run(text: str=None, image: UploadFile=File(None), audio: UploadFile=File(None)):
    
    img_path=None
    audio_path=None
    
    if image:
        img_path="temp.jpg"
        with open(img_path,"wb") as f:
            f.write(await image.read())
    
    if audio:
        audio_path="temp.wav"
        with open(audio_path,"wb") as f:
            f.write(await audio.read())
    
    return analyze(text,img_path,audio_path)
