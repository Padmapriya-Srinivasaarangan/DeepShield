
import torch
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

MODEL_NAME = "rasbt/ai-text-detector-distilbert"

print("Loading DeepShield Text Detector...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)

model.eval()

print("Text detection model loaded successfully!")


def detect_text(text):

    if not text or not text.strip():
        raise ValueError("Please provide some text.")

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=512,
        padding=True
    )

    with torch.no_grad():
        outputs = model(**inputs)
        probabilities = torch.softmax(
            outputs.logits, dim=-1
        )[0]

    human_score = probabilities[0].item() * 100
    ai_score = probabilities[1].item() * 100

    prediction = (
        "Human-Written Text"
        if human_score > ai_score
        else "AI-Written Text"
    )

    return {
        "modality": "text",
        "prediction": prediction,
        "confidence": round(max(human_score, ai_score), 2),
        "scores": {
            "human": round(human_score, 2),
            "ai": round(ai_score, 2)
        },
        "status": "completed"
    }


if __name__ == "__main__":

    text = input("\nEnter text to analyse:\n")

    result = detect_text(text)

    print("\n--- DeepShield Text Detection ---")
    print(result)
