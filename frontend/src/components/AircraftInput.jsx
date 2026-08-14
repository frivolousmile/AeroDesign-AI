import { useState } from "react";
import Aircraft3D from "./Aircraft3D";

function AircraftInput() {
  // Aircraft design parameters
  const [mtow, setMtow] = useState("");
  const [wingArea, setWingArea] = useState("");
  const [wingspan, setWingspan] = useState("");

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

  // Send all aircraft parameters to Flask
  const calculateAircraft = async () => {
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

      // Check if Flask returned an error
      if (!response.ok) {
        console.error("Backend error:", data);
        return;
      }

      // Store complete response
      setResults(data);

    } catch (error) {
      console.error("Aircraft calculation error:", error);
    }
  };

  return (
    <div>
      <h2>Aircraft Design Parameters</h2>

      <h3>Aircraft Parameters</h3>

      <label>
        MTOW (kg)
        <input
          type="number"
          placeholder="e.g. 1000"
          value={mtow}
          onChange={(e) => setMtow(e.target.value)}
        />
      </label>

      <br />

      <label>
        Wing Area (m²)
        <input
          type="number"
          placeholder="e.g. 15"
          value={wingArea}
          onChange={(e) => setWingArea(e.target.value)}
        />
      </label>

      <br />

      <label>
        Wingspan (m)
        <input
          type="number"
          placeholder="e.g. 12"
          value={wingspan}
          onChange={(e) => setWingspan(e.target.value)}
        />
      </label>

      <h3>Flight Conditions</h3>

      <label>
        Air Density (kg/m³)
        <input
          type="number"
          placeholder="e.g. 1.225"
          value={airDensity}
          onChange={(e) => setAirDensity(e.target.value)}
        />
      </label>

      <br />

      <label>
        Velocity (m/s)
        <input
          type="number"
          placeholder="e.g. 40"
          value={velocity}
          onChange={(e) => setVelocity(e.target.value)}
        />
      </label>

      <h3>Aerodynamic Parameters</h3>

      <label>
        Lift Coefficient (CL)
        <input
          type="number"
          step="0.01"
          placeholder="e.g. 0.8"
          value={liftCoefficient}
          onChange={(e) => setLiftCoefficient(e.target.value)}
        />
      </label>

      <br />

      <label>
        Maximum Lift Coefficient (CLmax)
        <input
          type="number"
          step="0.01"
          placeholder="e.g. 1.5"
          value={clMax}
          onChange={(e) => setClMax(e.target.value)}
        />
      </label>

      <br />

      <label>
        Drag Coefficient (CD)
        <input
          type="number"
          step="0.01"
          placeholder="e.g. 0.03"
          value={dragCoefficient}
          onChange={(e) => setDragCoefficient(e.target.value)}
        />
      </label>

      <h3>Propulsion</h3>

      <label>
        Thrust (N)
        <input
          type="number"
          placeholder="e.g. 3000"
          value={thrust}
          onChange={(e) => setThrust(e.target.value)}
        />
      </label>

      <br />
      <br />

      <button onClick={calculateAircraft}>
        Design Aircraft
      </button>

      {/* Performance Results */}
      {results && (
        <div>
          <h2>Performance Results</h2>

          <p>
            <strong>Wing Loading:</strong>{" "}
            {results.performance.wing_loading} kg/m²
          </p>

          <p>
            <strong>Aspect Ratio:</strong>{" "}
            {results.performance.aspect_ratio}
          </p>

          <p>
            <strong>Lift:</strong>{" "}
            {results.performance.lift} N
          </p>

          <p>
            <strong>Drag:</strong>{" "}
            {results.performance.drag} N
          </p>

          <p>
            <strong>Stall Speed:</strong>{" "}
            {results.performance.stall_speed} m/s
          </p>

          <p>
            <strong>Rate of Climb:</strong>{" "}
            {results.performance.rate_of_climb} m/s
          </p>

          <p>
            <strong>Thrust-to-Weight Ratio:</strong>{" "}
            {results.performance.thrust_to_weight_ratio}
          </p>
        </div>
      )}

      {/* 3D Aircraft */}
      {results && results.geometry && (
        <div>
          <h2>3D Aircraft</h2>

          <Aircraft3D
            geometry={results.geometry}
          />
        </div>
      )}
    </div>
  );
}

export default AircraftInput;