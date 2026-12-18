
import sys
import tempfile
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# Connect backend to ML engine
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ML_ENGINE_PATH = PROJECT_ROOT / "ml-engine"

sys.path.insert(0, str(ML_ENGINE_PATH))

from src.text_detector import detect_text
from src.image_detector import detect_image
from src.garystafford_audio_detector import predict_audio
from src.video_detector import predict_video


app = FastAPI(
    title="DeepShield API",
    description="Multimodal AI Content Detection API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Supported file formats
ALLOWED_EXTENSIONS = {
    "image": {".jpg", ".jpeg", ".png", ".webp"},
    "audio": {".wav", ".mp3", ".ogg", ".flac"},
    "video": {".mp4", ".avi", ".mov", ".mkv"}
}


@app.get("/")
def home():
    return {
        "project": "DeepShield",
        "message": "DeepShield API is running!",
        "status": "online"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


# Temporary file handler
async def save_upload(upload: UploadFile, modality: str):

    extension = Path(upload.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS[modality]:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported {modality} file format."
        )

    content = await upload.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    temp = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=extension
    )

    temp.write(content)
    temp.close()

    return temp.name


# TEXT DETECTION
@app.post("/api/detect/text")
def text_detection(data: dict):

    text = data.get("text", "").strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter some text."
        )

    try:
        return detect_text(text)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Text detection failed: {str(e)}"
        )


# IMAGE DETECTION
@app.post("/api/detect/image")
async def image_detection(file: UploadFile = File(...)):

    temp_path = await save_upload(file, "image")

    try:
        result = detect_image(temp_path)
        return result

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Image detection failed: {str(e)}"
        )

    finally:
        Path(temp_path).unlink(missing_ok=True)


# AUDIO DETECTION
@app.post("/api/detect/audio")
async def audio_detection(file: UploadFile = File(...)):

    temp_path = await save_upload(file, "audio")

    try:
        result = predict_audio(temp_path)
        return result

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Audio detection failed: {str(e)}"
        )

    finally:
        Path(temp_path).unlink(missing_ok=True)


# VIDEO DETECTION
@app.post("/api/detect/video")
async def video_detection(file: UploadFile = File(...)):

    temp_path = await save_upload(file, "video")

    try:
        result = predict_video(temp_path)

        fake_score = result["fake_probability"] * 100
        real_score = result["real_probability"] * 100

        return {
            "modality": "video",
            "prediction": result["prediction"],
            "confidence": round(
                max(fake_score, real_score), 2
            ),
            "scores": {
                "real": round(real_score, 2),
                "fake": round(fake_score, 2)
            },
            "status": "completed"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Video detection failed: {str(e)}"
        )

    finally:
        Path(temp_path).unlink(missing_ok=True)
