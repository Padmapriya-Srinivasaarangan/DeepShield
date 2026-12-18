from src.text_detector import detect_text
from src.image_detector import detect_image
from src.garystafford_audio_detector import predict_audio
from src.video_detector import predict_video

def detect_multimodal(
    text=None,
    image_path=None,
    audio_path=None,
    video_path=None
):

    results = {}

    if text:
        results["text"] = detect_text(text)

    if image_path:
        results["image"] = detect_image(image_path)

    if audio_path:
        results["audio"] = predict_audio(audio_path)

    if video_path:
        results["video"] = predict_video(video_path)

    return {
        "project": "DeepShield",
        "results": results,
        "modalities_detected": list(results.keys()),
        "total_modalities": len(results)
    }