import { useState } from "react";
import Aircraft3D from "./Aircraft3D";
import SavedDesigns from "./SavedDesigns";

function AircraftInput() {
  // Aircraft design parameters
  const [mtow, setMtow] = useState("");
  const [wingArea, setWingArea] = useState("");
  const [wingspan, setWingspan] = useState("");

  const [taperRatio, setTaperRatio] = useState("0.4");
  const [sweepAngle, setSweepAngle] = useState("5");

  // Flight conditions
  const [airDensity, setAirDensity] = useState("");
  const [velocity, setVelocity] = useState("");

  // Aerodynamic parameters
  const [liftCoefficient, setLiftCoefficient] = useState("");
  const [clMax, setClMax] = useState("");
  const [dragCoefficient, setDragCoefficient] = useState("");

  // Propulsion parameters
  const [thrust, setThrust] = useState("");

  // Store complete aircraft design result
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);

  const [simulateFlight, setSimulateFlight] = useState(false);

  // Save/Load design state
  const [designName, setDesignName] = useState("");
  const [designManufacturer, setDesignManufacturer] = useState("");
  const [saveMessage, setSaveMessage] = useState(null);
  const [saveError, setSaveError] = useState(null);
  const [savedListRefresh, setSavedListRefresh] = useState(0);

  const calculateAircraft = async () => {
    setError(null);

    try {
      const response = await fetch(
        "http://127.0.0.1:5000/calculate/design-aircraft",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            mtow: Number(mtow),
            wing_area: Number(wingArea),
            wingspan: Number(wingspan),
            taper_ratio: Number(taperRatio),
            sweep_angle_deg: Number(sweepAngle),
            air_density: Number(airDensity),
            velocity: Number(velocity),
            lift_coefficient: Number(liftCoefficient),
            cl_max: Number(clMax),
            drag_coefficient: Number(dragCoefficient),
            thrust: Number(thrust),
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        setError(data.error || "Something went wrong.");
        return;
      }

      setResults(data);

    } catch (err) {
      setError("Could not reach the backend. Is Flask running?");
      console.error(err);
    }
  };

  const saveDesign = async () => {
    setSaveMessage(null);
    setSaveError(null);

    if (!designName.trim()) {
      setSaveError("Please enter a name for this design before saving.");
      return;
    }

    try {
      const response = await fetch("http://127.0.0.1:5000/aircraft", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          name: designName,
          manufacturer: designManufacturer || "Unspecified",
          mtow: Number(mtow),
          wing_area: Number(wingArea),
          wingspan: Number(wingspan),
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        setSaveError(data.error || "Could not save design.");
        return;
      }

      setSaveMessage(`"${data.aircraft.name}" saved successfully.`);
      setSavedListRefresh((prev) => prev + 1);

    } catch (err) {
      setSaveError("Could not reach the backend. Is Flask running?");
      console.error(err);
    }
  };

  // Loads a saved design's stored fields back into the form.
  // Note: only name/manufacturer/mtow/wing_area/wingspan are persisted -
  // flight condition and aerodynamic coefficient fields are left as-is.
  const loadDesign = (design) => {
    setDesignName(design.name);
    setDesignManufacturer(design.manufacturer);
    setMtow(String(design.mtow));
    setWingArea(String(design.wing_area));
    setWingspan(String(design.wingspan));
    setSaveMessage(`Loaded "${design.name}" into the form below.`);
    setSaveError(null);
  };

  return (
    <div>
      <div className="dashboard-grid">

        {/* LEFT COLUMN - Design Inputs */}
        <div className="panel">
          <h2>Design Inputs</h2>

          <div className="section-label">Aircraft Parameters</div>

          <div className="field-group">
            <label>MTOW (kg)</label>
            <input
              type="number"
              placeholder="e.g. 1000"
              value={mtow}
              onChange={(e) => setMtow(e.target.value)}
            />
          </div>

          <div className="field-group">
            <label>Wing Area (m²)</label>
            <input
              type="number"
              placeholder="e.g. 15"
              value={wingArea}
              onChange={(e) => setWingArea(e.target.value)}
            />
          </div>

          <div className="field-group">
            <label>Wingspan (m)</label>
            <input
              type="number"
              placeholder="e.g. 12"
              value={wingspan}
              onChange={(e) => setWingspan(e.target.value)}
            />
          </div>

          <div className="field-group">
            <label>Taper Ratio (tip / root chord)</label>
            <input
              type="number"
              step="0.05"
              placeholder="e.g. 0.4"
              value={taperRatio}
              onChange={(e) => setTaperRatio(e.target.value)}
            />
          </div>

          <div className="field-group">
            <label>Wing Sweep Angle (deg)</label>
            <input
              type="number"
              step="1"
              placeholder="e.g. 5"
              value={sweepAngle}
              onChange={(e) => setSweepAngle(e.target.value)}
            />
          </div>

          <div className="section-label">Flight Conditions</div>

          <div className="field-group">
            <label>Air Density (kg/m³)</label>
            <input
              type="number"
              placeholder="e.g. 1.225"
              value={airDensity}
              onChange={(e) => setAirDensity(e.target.value)}
            />
          </div>

          <div className="field-group">
            <label>Velocity (m/s)</label>
            <input
              type="number"
              placeholder="e.g. 40"
              value={velocity}
              onChange={(e) => setVelocity(e.target.value)}
            />
          </div>

          <div className="section-label">Aerodynamic Parameters</div>

          <div className="field-group">
            <label>Lift Coefficient (CL)</label>
            <input
              type="number"
              step="0.01"
              placeholder="e.g. 0.8"
              value={liftCoefficient}
              onChange={(e) => setLiftCoefficient(e.target.value)}
            />
          </div>

          <div className="field-group">
            <label>Maximum Lift Coefficient (CLmax)</label>
            <input
              type="number"
              step="0.01"
              placeholder="e.g. 1.5"
              value={clMax}
              onChange={(e) => setClMax(e.target.value)}
            />
          </div>

          <div className="field-group">
            <label>Drag Coefficient (CD)</label>
            <input
              type="number"
              step="0.01"
              placeholder="e.g. 0.03"
              value={dragCoefficient}
              onChange={(e) => setDragCoefficient(e.target.value)}
            />
          </div>

          <div className="section-label">Propulsion</div>

          <div className="field-group">
            <label>Thrust (N)</label>
            <input
              type="number"
              placeholder="e.g. 3000"
              value={thrust}
              onChange={(e) => setThrust(e.target.value)}
            />
          </div>

          <button className="btn-primary" onClick={calculateAircraft}>
            Design Aircraft
          </button>

          {error && <div className="error-banner">{error}</div>}
        </div>

        {/* RIGHT COLUMN - 3D Aircraft */}
        <div className="panel">
          <h2>3D Aircraft</h2>

          {results && results.geometry ? (
            <>
              <button
                className="btn-secondary"
                onClick={() => setSimulateFlight((prev) => !prev)}
              >
                {simulateFlight ? "Stop Flight Simulation" : "Start Flight Simulation"}
              </button>

              <div style={{ marginTop: "12px" }}>
                <Aircraft3D
                  geometry={results.geometry}
                  performance={{
                    ...results.performance,
                    velocity: Number(velocity)
                  }}
                  simulate={simulateFlight}
                />
              </div>
            </>
          ) : (
            <p style={{ color: "var(--text)" }}>
              Fill in the design inputs and click "Design Aircraft" to see the 3D model here.
            </p>
          )}
        </div>

      </div>

      {/* PERFORMANCE - full width row */}
      {results && (
        <div className="panel">
          <h2>Performance</h2>

          <div className="stat-grid">
            <div className="stat-card">
              <div className="stat-label">Wing Loading</div>
              <div className="stat-value">
                {results.performance.wing_loading}
                <span className="stat-unit"> kg/m²</span>
              </div>
            </div>

            <div className="stat-card">
              <div className="stat-label">Aspect Ratio</div>
              <div className="stat-value">{results.performance.aspect_ratio}</div>
            </div>

            <div className="stat-card">
              <div className="stat-label">Lift</div>
              <div className="stat-value">
                {results.performance.lift}
                <span className="stat-unit"> N</span>
              </div>
            </div>

            <div className="stat-card">
              <div className="stat-label">Drag</div>
              <div className="stat-value">
                {results.performance.drag}
                <span className="stat-unit"> N</span>
              </div>
            </div>

            <div className="stat-card">
              <div className="stat-label">Stall Speed</div>
              <div className="stat-value">
                {results.performance.stall_speed}
                <span className="stat-unit"> m/s</span>
              </div>
            </div>

            <div className="stat-card">
              <div className="stat-label">Rate of Climb</div>
              <div className="stat-value">
                {results.performance.rate_of_climb}
                <span className="stat-unit"> m/s</span>
              </div>
            </div>

            <div className="stat-card">
              <div className="stat-label">Thrust-to-Weight</div>
              <div className="stat-value">{results.performance.thrust_to_weight_ratio}</div>
            </div>
          </div>
        </div>
      )}

      {/* SAVE / LOAD DESIGNS */}
      <div className="panel">
        {results && results.geometry && (
          <>
            <h2>Save This Design</h2>

            <div className="field-group">
              <label>Design Name</label>
              <input
                type="text"
                placeholder="e.g. Falcon Mk1"
                value={designName}
                onChange={(e) => setDesignName(e.target.value)}
              />
            </div>

            <div className="field-group">
              <label>Manufacturer</label>
              <input
                type="text"
                placeholder="e.g. AeroDesign-AI"
                value={designManufacturer}
                onChange={(e) => setDesignManufacturer(e.target.value)}
              />
            </div>

            <button className="btn-primary" onClick={saveDesign}>
              Save Design
            </button>

            {saveMessage && (
              <p style={{ color: "var(--accent)", marginTop: "10px" }}>{saveMessage}</p>
            )}
            {saveError && <div className="error-banner">{saveError}</div>}

            <hr style={{ margin: "20px 0", border: "none", borderTop: "1px solid var(--border)" }} />
          </>
        )}

        <SavedDesigns onLoad={loadDesign} refreshSignal={savedListRefresh} />
      </div>

    </div>
  );
}

export default AircraftInput;
