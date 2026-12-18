
from transformers import pipeline

MODEL_NAME = "prithivMLmods/AI-vs-Deepfake-vs-Real"

image_classifier = None


def load_image_model():

    global image_classifier

    if image_classifier is None:

        print("Loading image detection model...")

        image_classifier = pipeline(
            "image-classification",
            model=MODEL_NAME,
            device=-1
        )

        print("Image model loaded successfully!")

    return image_classifier


def detect_image(image_path):

    classifier = load_image_model()

    results = classifier(image_path, top_k=3)

    best_result = max(
        results,
        key=lambda item: item["score"]
    )

    scores = {
        item["label"]: round(
            float(item["score"]) * 100, 2
        )
        for item in results
    }

    confidence = float(best_result["score"]) * 100

    return {
        "modality": "image",
        "prediction": best_result["label"],
        "confidence": round(confidence, 2),
        "confidence_raw": round(
            float(best_result["score"]), 4
        ),
        "scores": scores,
        "all_scores": results,
        "status": "completed"
    }
