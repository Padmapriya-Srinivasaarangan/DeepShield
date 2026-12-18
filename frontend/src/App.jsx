
import {
  LayoutDashboard,
  FileText,
  Image,
  Mic,
  Video,
  Activity,
  ArrowUpRight
} from "lucide-react";

import { useState } from "react";

import Detection from "./pages/Detection";
import DeepShieldLogo from "./assets/deepsheild.jpeg";

import "./App.css";

const detectors = [
  {
    title: "Text Detection",
    description: "Analyze written content to identify potentially AI-generated text.",
    icon: FileText,
    type: "text"
  },
  {
    title: "Image Detection",
    description: "Screen images for artificial generation and potential manipulation.",
    icon: Image,
    type: "image"
  },
  {
    title: "Audio Detection",
    description: "Analyze audio recordings for potentially AI-generated speech.",
    icon: Mic,
    type: "audio"
  },
  {
    title: "Video Detection",
    description: "Screen video content for signs of potential manipulation.",
    icon: Video,
    type: "video"
  }
];

function App() {
  const [page, setPage] = useState("dashboard");
  const [selectedMode, setSelectedMode] = useState("text");

  const openDetection = (mode = "text") => {
    setSelectedMode(mode);
    setPage("detection");
  };

  const openPage = (pageName) => {
    setPage(pageName);
  };

  const currentDetector = detectors.find(
    (item) => item.type === selectedMode
  );

  return (
    <div className="app">

      {/* SIDEBAR */}
      <aside className="sidebar">

        {/* DEEPSHIELD LOGO */}
        <div className="logo">
          <div className="logo-icon">
            <img
              src={DeepShieldLogo}
              alt="DeepShield Logo"
              className="sidebar-logo"
            />
          </div>

          <div className="logo-name">
            Deep<span>Shield</span>
          </div>
        </div>

        <div className="nav-title">WORKSPACE</div>

        <div
          className={`nav-item ${
            page === "dashboard" ? "active" : ""
          }`}
          onClick={() => openPage("dashboard")}
        >
          <LayoutDashboard size={19} />
          <span className="nav-label">Dashboard</span>
        </div>

        <div className="nav-title">DETECTION</div>

        {detectors.map((item) => {
          const Icon = item.icon;

          return (
            <div
              className={`nav-item ${
                page === "detection" &&
                selectedMode === item.type
                  ? "active"
                  : ""
              }`}
              key={item.type}
              onClick={() => openDetection(item.type)}
            >
              <Icon size={19} />
              <span className="nav-label">{item.title}</span>
            </div>
          );
        })}

      </aside>

      {/* MAIN CONTENT */}
      <main className="main">

        {/* DASHBOARD */}
        {page === "dashboard" && (
          <>
            <header className="topbar">
              <div>
                <h2>Dashboard</h2>
                <p>Multimodal AI Content Detection Platform</p>
              </div>

              <div className="status">
                <Activity
                  size={13}
                  style={{ display: "inline", marginRight: 6 }}
                />
                System Online
              </div>
            </header>

            <section className="welcome">
              <h1>
                Welcome to{" "}
                <span className="gradient-text">DeepShield</span>
              </h1>

              <p>
                Detect, analyze and screen digital content using
                AI-powered multimodal detection technology.
              </p>
            </section>

            <h2 className="section-title">Detection Modules</h2>

            <section className="detector-grid">
              {detectors.map((item) => {
                const Icon = item.icon;

                return (
                  <div className="detector-card" key={item.type}>
                    <div className="card-icon">
                      <Icon size={24} />
                    </div>

                    <h3>{item.title}</h3>
                    <p>{item.description}</p>

                    <button
                      className="analyze-btn"
                      onClick={() => openDetection(item.type)}
                    >
                      Start Analysis <ArrowUpRight size={15} />
                    </button>
                  </div>
                );
              })}
            </section>

            <div className="bottom-note">
              <strong>About DeepShield</strong>
              <br />
              DeepShield is a research-oriented multimodal screening
              platform. Results are preliminary indicators and should
              not be treated as definitive forensic conclusions.
            </div>
          </>
        )}

        {/* DETECTION PAGE */}
        {page === "detection" && (
          <>
            <header className="topbar">
              <div>
                <h2>{currentDetector?.title || "Content Analysis"}</h2>
                <p>DeepShield Detection Workspace</p>
              </div>

              <div className="status">
                <Activity
                  size={13}
                  style={{ display: "inline", marginRight: 6 }}
                />
                System Online
              </div>
            </header>

            <Detection
              key={selectedMode}
              initialMode={selectedMode}
            />
          </>
        )}

      </main>
    </div>
  );
}

export default App;
