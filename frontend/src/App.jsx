import { useState } from "react";
import AircraftInput from "./components/AircraftInput";
import DesignRecommendation from "./components/DesignRecommendation";
import "./Dashboard.css";

function App() {
  const [activeTab, setActiveTab] = useState("manual");

  return (
    <div className="app-shell">

      <div className="app-header">
        <div>
          <h1>AeroDesign-AI</h1>
          <p>Aircraft Design Dashboard</p>
        </div>
      </div>

      <div className="tab-bar">
        <button
          className={`tab-button ${activeTab === "manual" ? "active" : ""}`}
          onClick={() => setActiveTab("manual")}
        >
          Manual Design
        </button>

        <button
          className={`tab-button ${activeTab === "ai" ? "active" : ""}`}
          onClick={() => setActiveTab("ai")}
        >
          AI Design Recommendation
        </button>
      </div>

      {activeTab === "manual" && <AircraftInput />}
      {activeTab === "ai" && <DesignRecommendation />}

    </div>
  );
}

export default App;
