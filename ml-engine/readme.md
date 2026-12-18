# DeepShield – Multimodal AI Detection Engine

## Overview

DeepShield is an AI-powered multimodal detection system designed to analyse digital content and identify potential AI-generated or manipulated media.

The ML Engine uses pretrained machine learning models to independently analyse four content modalities:

- Text Detection
- Image Detection
- Audio Detection
- Video Detection

The system provides prediction labels and model confidence scores to support preliminary content screening.

## Features

### 1. Text Detection
- Analyses text input.
- Uses a pretrained DistilBERT-based classification model.
- Classifies text as Human-Written or AI-Written.

### 2. Image Detection
- Analyses uploaded images.
- Uses a Vision Transformer (ViT)-based classification model.
- Supports three prediction classes:
  - Real
  - Deepfake
  - Artificial
- Currently experimental; predictions require further validation.

### 3. Audio Detection
- Analyses audio files.
- Uses a pretrained audio classification model.
- Produces Real and Fake prediction scores.

### 4. Video Detection
- Analyses video files.
- Uses the MARS ONNX model.
- Produces Likely Authentic or Likely Manipulated predictions.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Deep Learning | PyTorch |
| Model Framework | Hugging Face Transformers |
| Image Processing | Pillow |
| Audio Processing | Librosa |
| Video Processing | OpenCV |
| Model Runtime | ONNX Runtime |
| Numerical Processing | NumPy |

## Project Structure

```text
ml-engine/
│
├── models/
│   ├── garystafford_audio/
│   └── mars/
│       └── model.onnx
│
├── samples/
│   ├── image/
│   │   ├── real/
│   │   └── ai/
│   ├── audio/
│   │   ├── real/
│   │   └── ai/
│   └── video/
│       ├── real/
│       └── ai/
│
├── src/
│   ├── text_detector.py
│   ├── image_detector.py
│   ├── garystafford_audio_detector.py
│   ├── video_detector.py
│   └── multimodal_detector.py
│
├── tests/
│   ├── test_image.py
│   ├── test_video.py
│   ├── test_garystafford_audio.py
│   └── test_multimodal.py
│
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd ml-engine
```

Replace `YOUR_REPOSITORY_URL` with the actual repository URL.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run DeepShield

```bash
python -m tests.test_multimodal
```

## Detection Workflow

1. The user provides text or uploads a media file.
2. The selected modality is passed to its corresponding detection module.
3. The pretrained model processes the input.
4. The model generates classification scores.
5. DeepShield displays the prediction and associated scores.

Each modality operates through an independent detection pipeline coordinated by the multimodal detection module.

## Limitations

- Model predictions are not definitive proof of authenticity or manipulation.
- Performance may vary depending on image quality, audio quality, video compression and unseen manipulation techniques.
- The image detection module is experimental and requires additional validation.
- Confidence scores represent model outputs and are not necessarily calibrated probabilities.
- The current system does not perform cross-modal audio-video synchronisation analysis.

## Future Enhancements

- Improve image detection accuracy through additional model evaluation.
- Introduce uncertainty-aware predictions.
- Expand validation datasets.
- Integrate all detection modules into a unified web application.
- Improve multimodal analysis and cross-modal consistency checks.

## Disclaimer

DeepShield is intended as a preliminary AI-content screening and research project. Its predictions should not be treated as conclusive forensic evidence. Human review and independent verification are recommended for important decisions.

## Project

**DeepShield – Multimodal AI Content Detection System**

Developed as an AI/ML project.
