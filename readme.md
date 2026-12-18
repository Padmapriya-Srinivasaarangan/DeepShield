# 🛡️ DeepShield – Multimodal AI & Deepfake Detection Platform

**Detect. Analyze. Protect.**

DeepShield is an AI-powered multimodal detection platform designed to identify potentially AI-generated and manipulated digital content across four major modalities: **Text, Images, Audio and Videos**.

The platform integrates multiple machine learning models into a unified application, providing users with a centralized interface to analyze digital content and view model-generated predictions and confidence scores.

---

## 🚀 Project Overview

With the rapid development of Artificial Intelligence and Generative AI technologies, distinguishing authentic digital content from AI-generated or manipulated content has become increasingly challenging.

DeepShield addresses this challenge by combining four specialized detection systems into one platform.

### Supported Detection Modules

| Module | Description |
|---|---|
| 📝 Text Detection | Identifies whether text is potentially AI-generated or human-written. |
| 🖼️ Image Detection | Classifies images into AI-generated, deepfake and real categories. |
| 🎙️ Audio Detection | Analyzes voice recordings to identify potentially synthetic or fake audio. |
| 🎬 Video Detection | Analyzes video content to estimate the possibility of manipulation. |

---

## ✨ Key Features

- Multimodal AI detection in a single platform.
- Four specialized detection modules.
- AI-generated text detection.
- AI and deepfake image classification.
- Real and fake audio classification.
- Video deepfake detection.
- Machine learning model integration.
- Confidence score and prediction display.
- Interactive dashboard.
- File upload functionality.
- FastAPI-powered backend.
- React-based frontend.
- Modular ML engine architecture.
- REST API communication.

---

## 🧠 AI Models Integrated

DeepShield combines four specialized pretrained detection models and model implementations.

| Modality | Model Used | Framework / Architecture | Purpose |
|---|---|---|---|
| Text | `rasbt/ai-text-detector-distilbert` | DistilBERT | AI-generated text detection |
| Image | `prithivMLmods/AI-vs-Deepfake-vs-Real` | Image Classification | AI, deepfake and real image classification |
| Audio | Gary Stafford Audio Deepfake Detector | Hugging Face Transformers | Real and fake voice detection |
| Video | MARS | ONNX Runtime | Video deepfake detection |

### 1. Text Detection – DistilBERT

**Model:** `rasbt/ai-text-detector-distilbert`

- Uses the DistilBERT transformer architecture.
- Integrated using Hugging Face Transformers.
- Analyzes textual content.
- Predicts whether the submitted text is AI-generated or human-written.
- Provides prediction and confidence information.

**Implementation:** `ml-engine/src/text_detector.py`

### 2. Image Detection – AI vs Deepfake vs Real

**Model:** `prithivMLmods/AI-vs-Deepfake-vs-Real`

- Uses a pretrained image classification model.
- Integrated using Hugging Face Transformers.
- Processes uploaded images.
- Classifies images into AI-generated, deepfake and real categories.
- Provides prediction and classification scores.

**Implementation:** `ml-engine/src/image_detector.py`

### 3. Audio Detection – Gary Stafford Audio Detector

**Model:** Gary Stafford audio detection model.

- Uses a pretrained audio classification model.
- Integrated using Hugging Face Transformers.
- Uses the locally configured model checkpoint.
- Analyzes uploaded audio recordings.
- Predicts real or fake audio classifications.
- Provides prediction and confidence information.

**Local model directory:** `ml-engine/models/garystafford_audio`

**Implementation:** `ml-engine/src/garystafford_audio_detector.py`

### 4. Video Detection – MARS

**Model:** MARS (ONNX)

- Uses an ONNX-based video detection model.
- Integrated using ONNX Runtime.
- Processes uploaded video content.
- Estimates the probability of fake or manipulated content.
- Generates a real/fake prediction.

**Local model directory:** `ml-engine/models/mars/`

**Model file:** `model.onnx`

**Implementation:** `ml-engine/src/video_detector.py`

### Combined Model Architecture

```text
                  DEEPSHIELD
                      |
             Multimodal Detection
                      |
          +-----------+-----------+
          |           |           |
         TEXT       IMAGE       AUDIO       VIDEO
          |           |           |           |
      DistilBERT  Image Model  Gary Stafford  MARS
                              Audio Model    ONNX
          |           |           |           |
          +-----------+-----------+-----------+
                      |
              Machine Learning
                  Predictions
                      |
              Detection Results
                      |
                React Dashboard
```

**Note:** Each detector operates as a specialized component. Their predictions are model-based estimates and should not be treated as definitive proof of authenticity or manipulation.

---

## 🏗️ System Architecture

DeepShield follows a modular architecture consisting of three major components.

### Frontend Layer
- Provides the user interface.
- Displays the dashboard and detection workspaces.
- Accepts text input and media uploads.
- Communicates with the backend through REST APIs.
- Displays detection results.

### Backend Layer
- Built using FastAPI.
- Handles frontend API requests.
- Receives uploaded files.
- Connects the frontend with the ML engine.
- Returns model predictions and results.

### Machine Learning Layer
- Contains four specialized detection modules.
- Loads the required pretrained models.
- Processes text, image, audio and video inputs.
- Generates detection predictions.

---

## 🛠️ Technology Stack

### Frontend
- React.js
- Vite
- JavaScript
- HTML5
- CSS3
- Axios
- Lucide React

### Backend
- Python
- FastAPI
- Uvicorn
- REST API

### Machine Learning
- Hugging Face Transformers
- DistilBERT
- PyTorch
- ONNX Runtime
- Librosa
- Image Classification

### Development Tools
- Visual Studio Code
- Git
- GitHub
- PowerShell

---

## 📁 Project Structure

```text
DeepShield/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   │   └── deepsheild.jpeg
│   │   ├── pages/
│   │   │   ├── Detection.jsx
│   │   │   └── Detection.css
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── ml-engine/
│   ├── src/
│   │   ├── text_detector.py
│   │   ├── image_detector.py
│   │   ├── garystafford_audio_detector.py
│   │   ├── video_detector.py
│   │   └── multimodal_detector.py
│   │
│   ├── models/
│   │   ├── garystafford_audio/
│   │   └── mars/
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── readme.md
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure the following tools are installed:

- Python
- Node.js
- npm
- Git
- Visual Studio Code

### 1. Clone the Repository

```bash
git clone https://github.com/Padmapriya-Srinivasaarangan/DeepShield.git
cd DeepShield
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
python -m uvicorn main:app --reload --port 8000
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### 3. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Frontend URL:

http://localhost:5173

### 4. ML Engine Setup

The ML engine is maintained as a separate module within the project.

Install the required dependencies:

```bash
cd ml-engine
pip install -r requirements.txt
```

Ensure the required pretrained model checkpoints are available in their respective local directories.

**Important:** Model weights and large model files are excluded from this GitHub repository. They must be downloaded or configured separately according to the ML engine documentation.

The backend is configured to access the ML engine directory.

---

## 🔌 API Endpoints

DeepShield provides REST API endpoints for the four detection operations.

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/api/detect/text` | Analyze text content |
| POST | `/api/detect/image` | Analyze uploaded images |
| POST | `/api/detect/audio` | Analyze uploaded audio |
| POST | `/api/detect/video` | Analyze uploaded videos |

Interactive API documentation is available through FastAPI Swagger UI:

http://127.0.0.1:8000/docs

---

## 🔍 Detection Workflow

1. Launch the DeepShield application.
2. Access the dashboard.
3. Select the required detection category.
4. Enter text or upload the corresponding media file.
5. Submit the content for analysis.
6. The frontend sends the request to the FastAPI backend.
7. The backend invokes the corresponding ML detector.
8. The model processes the submitted content.
9. The backend returns the prediction and available confidence information.
10. The frontend displays the detection result.

---

## 🧪 Testing

DeepShield includes dedicated test files for its detection modules.

```text
ml-engine/
└── tests/
    ├── test_garystafford_audio.py
    ├── test_image.py
    ├── test_multimodal.py
    └── test_video.py
```

Tests can be executed using pytest after installing the required dependencies:

```bash
pytest
```

---

## 🔐 Security and Responsible Use

- Do not commit passwords, API keys or private environment variables.
- Large model files and virtual environments are excluded from Git.
- Uploaded media should be handled responsibly.
- Obtain permission before analyzing private or sensitive content.
- Model predictions may contain false positives and false negatives.
- Detection results should be considered supporting information rather than conclusive evidence.

---

## 🚧 Future Enhancements

- Improved multimodal detection capabilities.
- Enhanced detection result visualization.
- Detection history and analytics.
- Advanced deepfake detection models.
- Improved video analysis capabilities.
- Model evaluation and benchmarking.
- Cloud deployment and scalability.
- Improved user experience and reporting.

---

## 👩‍💻 Developer

**Padmapriya Srinivasarangan**

B.E. Computer Science and Engineering Student

GitHub: [Padmapriya-Srinivasaarangan](https://github.com/Padmapriya-Srinivasaarangan)

Project Repository: [DeepShield](https://github.com/Padmapriya-Srinivasaarangan/DeepShield)

---

## 📜 License

This project is currently maintained as an academic and development project. A formal open-source license can be added when the distribution terms are decided.

---

<p align="center">

**🛡️ DeepShield – Detect. Analyze. Protect.**

*Building a Safer Digital World Through AI.*

</p>