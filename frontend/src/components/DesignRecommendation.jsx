import { useState } from "react";
import Aircraft3D from "./Aircraft3D";

function DesignRecommendation() {
  const [targetMtow, setTargetMtow] = useState("");
  const [targetVelocity, setTargetVelocity] = useState("");
  const [thrust, setThrust] = useState("");
  const [priority, setPriority] = useState("efficiency");

  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const runComparison = async () => {
    setError(null);

    try {
      const response = await fetch(
        "http://127.0.0.1:5000/recommend/compare-designs",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            target_mtow: Number(targetMtow),
            target_velocity: Number(targetVelocity),
            thrust: Number(thrust),
            priority: priority,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        setError(data.error || "Something went wrong.");
        return;
      }

      setResult(data);

    } catch (err) {
      setError("Could not reach the backend. Is Flask running?");
      console.error(err);
    }
  };

  const recommendedDesign = result
    ? result.designs.find((d) => d.name === result.recommended_design)
    : null;

  return (
    <div>
      <div className="dashboard-grid">

        {/* LEFT COLUMN - Target requirements */}
        <div className="panel">
          <h2>Target Requirements</h2>
          <p style={{ color: "var(--text)", fontSize: "14px" }}>
            Enter your target requirements. Three candidate wing configurations
            will be generated and compared against your priority.
          </p>

          <div className="field-group">
            <label>Target MTOW (kg)</label>
            <input
              type="number"
              placeholder="e.g. 1000"
              value={targetMtow}
              onChange={(e) => setTargetMtow(e.target.value)}
            />
          </div>

          <div className="field-group">
            <label>Target Cruise Velocity (m/s)</label>
            <input
              type="number"
              placeholder="e.g. 40"
              value={targetVelocity}
              onChange={(e) => setTargetVelocity(e.target.value)}
            />
          </div>

          <div className="field-group">
            <label>Available Thrust (N)</label>
            <input
              type="number"
              placeholder="e.g. 3000"
              value={thrust}
              onChange={(e) => setThrust(e.target.value)}
            />
          </div>

          <div className="field-group">
            <label>Priority</label>
            <select
              value={priority}
              onChange={(e) => setPriority(e.target.value)}
            >
              <option value="efficiency">Efficiency (best lift-to-drag)</option>
              <option value="speed">Speed (lowest drag)</option>
              <option value="climb">Climb (best rate of climb)</option>
            </select>
          </div>

          <button className="btn-primary" onClick={runComparison}>
            Compare Designs
          </button>

          {error && <div className="error-banner">{error}</div>}
        </div>

        {/* RIGHT COLUMN - 3D preview of recommended design */}
        <div className="panel">
          <h2>3D Preview</h2>

          {recommendedDesign ? (
            <Aircraft3D
              geometry={recommendedDesign.geometry}
              performance={{
                ...recommendedDesign.performance,
                velocity: Number(targetVelocity)
              }}
              simulate={false}
            />
          ) : (
            <p style={{ color: "var(--text)" }}>
              Run a comparison to preview the recommended design here.
            </p>
          )}
        </div>

      </div>

      {/* COMPARISON TABLE - full width */}
      {result && (
        <div className="panel">
          <h2>
            Recommended: {result.recommended_design}
          </h2>
          <p style={{ color: "var(--text)", fontSize: "14px", marginBottom: "14px" }}>
            Priority used: {result.priority_used}
          </p>

          <table className="compare-table">
            <thead>
              <tr>
                <th>Design</th>
                <th>Wing Area (m²)</th>
                <th>Wingspan (m)</th>
                <th>Aspect Ratio</th>
                <th>Lift (N)</th>
                <th>Drag (N)</th>
                <th>L/D Ratio</th>
                <th>Stall Speed (m/s)</th>
                <th>Rate of Climb (m/s)</th>
              </tr>
            </thead>
            <tbody>
              {result.designs.map((design) => (
                <tr
                  key={design.name}
                  className={
                    design.name === result.recommended_design ? "recommended" : ""
                  }
                >
                  <td>{design.name}</td>
                  <td>{design.geometry.wing.wing_area.toFixed(2)}</td>
                  <td>{design.geometry.wing.wingspan.toFixed(2)}</td>
                  <td>{design.aspect_ratio_target}</td>
                  <td>{design.performance.lift}</td>
                  <td>{design.performance.drag}</td>
                  <td>{design.lift_to_drag_ratio}</td>
                  <td>{design.performance.stall_speed}</td>
                  <td>{design.performance.rate_of_climb}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default DesignRecommendation;
