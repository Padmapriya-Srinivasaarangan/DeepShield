
from src.video_detector import predict_video

VIDEO_PATH = "samples/video/ai/0048_fake.mp4"

print("\n--- DeepShield Video Detection ---")

try:
    result = predict_video(VIDEO_PATH)

    print("Prediction:", result["prediction"])
    print(
        "Fake Score:",
        f'{result["fake_probability"] * 100:.2f}%'
    )
    print(
        "Real Score:",
        f'{result["real_probability"] * 100:.2f}%'
    )

except Exception as e:
    print("Detection Error:", e)
