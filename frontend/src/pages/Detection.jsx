
import "./Detection.css";

import { useState } from "react";
import {
  UploadCloud,
  ShieldCheck,
  LoaderCircle,
  X,
} from "lucide-react";

import axios from "axios";

const API_URL = "http://127.0.0.1:8000";

const modes = {
  text: "Text Detection",
  image: "Image Detection",
  audio: "Audio Detection",
  video: "Video Detection",
};

const acceptedFiles = {
  image: ".jpg,.jpeg,.png,.webp",
  audio: ".wav,.mp3,.ogg,.flac",
  video: ".mp4,.avi,.mov,.mkv",
};

export default function Detection({ initialMode = "text" }) {
  const [text, setText] = useState("");
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const mode = initialMode;

  const analyzeContent = async () => {
    setLoading(true);
    setError("");
    setResult(null);

    try {
      let response;

      if (mode === "text") {
        response = await axios.post(
          `${API_URL}/api/detect/text`,
          { text }
        );
      } else {
        const formData = new FormData();
        formData.append("file", file);

        response = await axios.post(
          `${API_URL}/api/detect/${mode}`,
          formData
        );
      }

      setResult(response.data);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        err.response?.data?.error ||
        "Unable to analyze content. Please check the backend."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="detection-page">

      {/* DETECTION HEADING */}
      <div className="detection-heading">
        <span className="detection-tag">
          <ShieldCheck size={16} />
          AI CONTENT ANALYSIS
        </span>

        <h1>DeepShield Detection</h1>

        <p>
          Analyze text, images, audio and videos using AI.
        </p>
      </div>

      {/* DETECTION PANEL */}
      <div className="detection-panel">

        <h2>{modes[mode]}</h2>

        {/* TEXT DETECTION */}
        {mode === "text" ? (
          <textarea
            placeholder="Paste your text here for AI analysis..."
            value={text}
            onChange={(e) => {
              setText(e.target.value);
              setResult(null);
              setError("");
            }}
            rows={9}
          />
        ) : (

          /* IMAGE / AUDIO / VIDEO UPLOAD */
          <div className="upload-area">

            <input
              type="file"
              id="file-upload"
              accept={acceptedFiles[mode]}
              hidden
              onChange={(e) => {
                setFile(e.target.files?.[0] || null);
                setResult(null);
                setError("");
              }}
            />

            <label htmlFor="file-upload">
              <UploadCloud size={42} />

              <h3>Upload your {mode} file</h3>

              <p>Click here to browse files</p>

              <span>{acceptedFiles[mode]}</span>
            </label>

            {file && (
              <div className="selected-file">
                <span>{file.name}</span>

                <button
                  onClick={() => {
                    setFile(null);
                    setResult(null);
                    setError("");

                    const input = document.getElementById("file-upload");
                    if (input) input.value = "";
                  }}
                  type="button"
                >
                  <X size={18} />
                </button>
              </div>
            )}

          </div>
        )}

        {/* ANALYZE BUTTON */}
        <button
          className="analyze-button"
          onClick={analyzeContent}
          disabled={
            loading ||
            (mode === "text" ? !text.trim() : !file)
          }
        >
          {loading ? (
            <>
              <LoaderCircle className="spin" size={19} />
              Analyzing...
            </>
          ) : (
            <>
              <ShieldCheck size={19} />
              Analyze Content
            </>
          )}
        </button>

        {/* ERROR MESSAGE */}
        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

        {/* ANALYSIS RESULT */}
        {result && (
          <div className="result-panel">
            <h3>Analysis Result</h3>

            <pre>
              {JSON.stringify(result, null, 2)}
            </pre>

            <p>
              AI predictions are estimates and may contain errors.
            </p>
          </div>
        )}

      </div>
    </div>
  );
}
