import shutil
import tempfile
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from vision_parser import parse_schedule_image
from db import save_schedule, get_all_shifts, init_db

app = FastAPI()

# Allow our Next.js / React app (port 3000) to call this Python server (port 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/shifts")
def read_shifts():
    return get_all_shifts()

@app.post("/upload")
async def upload_schedule(file: UploadFile = File(...)):
    # Save the uploaded browser file temporarily so PIL/vision_parser can open it
    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name

    extraction = parse_schedule_image(tmp_path)
    save_schedule(extraction)
    return get_all_shifts()