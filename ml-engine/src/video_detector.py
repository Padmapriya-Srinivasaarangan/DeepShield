import os
import onnxruntime as ort
import cv2
import numpy as np


MODEL_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "models",
    "mars",
    "model.onnx"
)


def load_mars_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"MARS model not found: {MODEL_PATH}"
        )

    session = ort.InferenceSession(
        MODEL_PATH,
        providers=["CPUExecutionProvider"]
    )

    return session


def preprocess_frames(frames):
    """
    Convert extracted RGB frames into the MARS input format.
    """

    frames = np.asarray(frames, dtype=np.float32)

    # Convert pixel range from [0, 255] to [-1, 1]
    frames = (frames / 127.5) - 1.0

    # Convert NHWC to NCHW
    frames = np.transpose(frames, (0, 3, 1, 2))

    # Add batch dimension
    frames = np.expand_dims(frames, axis=0)

    return frames.astype(np.float32)



def predict_video(video_path):
    """
    Detect possible video manipulation using MARS.
    """

    session = load_mars_model()

    frames, n_valid = extract_video_frames(video_path)

    input_frames = preprocess_frames(frames)

    valid_frames = np.array([n_valid], dtype=np.int64)

    outputs = session.run(
        None,
        {
            "frames": input_frames,
            "n_valid": valid_frames
        }
    )

    fake_probability = float(outputs[0][0])

    return {
        "fake_probability": fake_probability,
        "real_probability": 1.0 - fake_probability,
        "prediction": (
            "Potentially Manipulated"
            if fake_probability >= 0.5
            else "Likely Authentic"
        )
    }




def extract_video_frames(video_path, start_frame=0):
    """
    Extract one MARS clip:
    64 frames, sampling every second source frame.
    """

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Unable to open video file.")

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if total_frames <= 0 or start_frame >= total_frames:
        cap.release()
        raise ValueError("No readable frames at this clip position.")

    frames = []

    for i in range(64):
        frame_index = start_frame + (i * 2)

        if frame_index >= total_frames:
            break

        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
        success, frame = cap.read()

        if not success:
            break

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = cv2.resize(frame, (336, 336))
        frames.append(frame)

    cap.release()

    if not frames:
        raise ValueError("Could not extract video frames.")

    n_valid = len(frames)

    while len(frames) < 64:
        frames.append(frames[-1].copy())

    return np.array(frames), n_valid
