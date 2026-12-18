
from pathlib import Path
import torch
import librosa
import torch.nn.functional as F

from transformers import (
    AutoModelForAudioClassification,
    AutoFeatureExtractor
)

MODEL_PATH = (
    Path(__file__).resolve().parents[1]
    / "models"
    / "garystafford_audio"
)

model = None
feature_extractor = None

device = "cuda" if torch.cuda.is_available() else "cpu"


def load_audio_model():

    global model, feature_extractor

    if model is None:

        print("Loading Gary Stafford audio detector...")

        feature_extractor = AutoFeatureExtractor.from_pretrained(
            str(MODEL_PATH)
        )

        model = AutoModelForAudioClassification.from_pretrained(
            str(MODEL_PATH)
        )

        model.to(device)
        model.eval()

        print("Audio model loaded successfully!")
        print("Labels:", model.config.id2label)


def predict_audio(audio_path):

    load_audio_model()

    audio, sample_rate = librosa.load(
        audio_path,
        sr=16000,
        mono=True
    )

    if len(audio) == 0:
        raise ValueError("Audio file is empty.")

    inputs = feature_extractor(
        audio,
        sampling_rate=16000,
        return_tensors="pt",
        padding=True
    )

    inputs = {
        key: value.to(device)
        for key, value in inputs.items()
    }

    with torch.no_grad():

        outputs = model(**inputs)

        probabilities = F.softmax(
            outputs.logits,
            dim=-1
        )[0]

    predicted_index = probabilities.argmax().item()

    label = model.config.id2label[predicted_index]

    real_score = probabilities[0].item() * 100
    fake_score = probabilities[1].item() * 100

    return {
        "modality": "audio",
        "prediction": label,
        "confidence": round(
            probabilities[predicted_index].item() * 100, 2
        ),
        "real_score": round(real_score, 2),
        "fake_score": round(fake_score, 2),
        "scores": {
            "real": round(real_score, 2),
            "fake": round(fake_score, 2)
        },
        "status": "completed"
    }
