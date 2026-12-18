
from src.garystafford_audio_detector import predict_audio

audio_path = "samples/audio/ai/sample3.flac"  

result = predict_audio(audio_path)

print("\n--- DeepShield Audio Detection ---")
print("Prediction:", result["prediction"])
print(f"Real Voice: {result['real_score']:.2f}%")
print(f"AI Voice: {result['fake_score']:.2f}%")
