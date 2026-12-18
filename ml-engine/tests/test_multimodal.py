
from pathlib import Path
from src.multimodal_detector import detect_multimodal


def main():

    while True:

        print("\n====================================")
        print("       DEEPSHIELD DETECTION")
        print("====================================")
        print("1. Text Detection")
        print("2. Image Detection")
        print("3. Audio Detection")
        print("4. Video Detection")
        print("5. Exit")

        choice = input("\nSelect detection model (1-5): ").strip()

        if choice == "5":
            print("\nThank you for using DeepShield!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("\nInvalid choice. Try again.")
            continue

        if choice == "1":

            text = input("\nEnter text to analyse: ").strip()

            if not text:
                print("Text cannot be empty.")
                continue

            result = detect_multimodal(text=text)

        elif choice in ["2", "3", "4"]:

            modality = {
                "2": "image",
                "3": "audio",
                "4": "video"
            }[choice]

            file_path = input(
                f"\nEnter {modality} file path: "
            ).strip().strip('"')

            if not Path(file_path).is_file():
                print("\nFile not found. Check the path.")
                continue

            result = detect_multimodal(
                **{f"{modality}_path": file_path}
            )

        else:
            continue

        print("\n========== DETECTION RESULT ==========")

        for modality, output in result["results"].items():

            print(f"\nModality: {modality.upper()}")

            for key, value in output.items():
                print(f"{key}: {value}")

        print("\n======================================")


if __name__ == "__main__":
    main()
