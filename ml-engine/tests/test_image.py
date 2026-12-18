from src.image_detector import detect_image

image_path = "samples/image/real/clint.jpeg"

result = detect_image(image_path)

print("\nIMAGE DETECTION RESULT")
print("----------------------")

for key, value in result.items():
    print(f"{key}: {value}")
