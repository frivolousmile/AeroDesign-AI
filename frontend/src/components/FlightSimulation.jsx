import { useRef, useState } from "react";
import { useFrame } from "@react-three/fiber";
import { Html } from "@react-three/drei";
import * as THREE from "three";

/*
  FlightPath animates a group (containing the aircraft model) through
  six phases: takeoff, climb, cruise, turn, descent, landing.

  Timing and speed are influenced by the aircraft's own computed
  performance numbers (velocity, rate_of_climb, stall_speed), so a
  higher-performance design visibly climbs faster / cruises faster
  than a weaker one, instead of every design animating identically.
*/
function FlightPath({ children, performance }) {
  const groupRef = useRef();
  const [phase, setPhase] = useState("Takeoff");

  // Clamp raw performance numbers into sane animation durations
  // (seconds) so the demo stays watchable regardless of input scale.
  const climbDuration = THREE.MathUtils.clamp(
    60 / Math.max(performance.rate_of_climb, 1),
    2,
    6
  );
  const cruiseSpeedFactor = THREE.MathUtils.clamp(
    performance.velocity / 40,
    0.5,
    2.5
  );

  // Takeoff roll: a higher stall speed means more ground run is needed
  // to reach flying speed, but a higher thrust-to-weight ratio means the
  // aircraft accelerates to that speed faster - so it shortens the roll.
  const thrustToWeight = Math.max(performance.thrust_to_weight_ratio, 0.05);
  const takeoffDuration = THREE.MathUtils.clamp(
    (performance.stall_speed / 15) / thrustToWeight,
    2,
    7
  );

  // A higher thrust-to-weight ratio means more spare power for climbing,
  // which shows up as a steeper climb-out pitch angle.
  const climbPitchAngle = THREE.MathUtils.clamp(
    0.15 + thrustToWeight * 0.3,
    0.15,
    0.55
  );

  const CRUISE_ALTITUDE = 4;
  const RUNWAY_START_X = 10;

  // Phase durations in seconds
  const durations = {
    takeoff: takeoffDuration,
    climb: climbDuration,
    cruise: 4 / cruiseSpeedFactor,
    turn: 3,
    descent: climbDuration,
    landing: 3
  };

  const order = ["takeoff", "climb", "cruise", "turn", "descent", "landing"];
  const totalDuration = order.reduce((sum, key) => sum + durations[key], 0);

  useFrame((state, delta) => {
    if (!groupRef.current) return;

    const t = state.clock.getElapsedTime() % totalDuration;

    let cursor = 0;
    let activePhase = order[0];
    let localT = 0;

    for (const key of order) {
      const dur = durations[key];
      if (t < cursor + dur) {
        activePhase = key;
        localT = (t - cursor) / dur; // 0 -> 1 progress within this phase
        break;
      }
      cursor += dur;
    }

    const g = groupRef.current;

    switch (activePhase) {
      case "takeoff": {
        // Accelerate down the runway, nose still on the ground
        g.position.x = THREE.MathUtils.lerp(RUNWAY_START_X, 4, localT);
        g.position.y = 0;
        g.rotation.set(0, 0, 0);
        break;
      }
      case "climb": {
        // Pitch nose up, gain altitude - pitch steepness scales with T/W
        g.position.x = THREE.MathUtils.lerp(4, -2, localT);
        g.position.y = THREE.MathUtils.lerp(0, CRUISE_ALTITUDE, localT);
        g.rotation.z = THREE.MathUtils.lerp(0, -climbPitchAngle, Math.min(localT * 2, 1));
        g.rotation.y = 0;
        break;
      }
      case "cruise": {
        // Level flight, constant altitude
        g.position.x = THREE.MathUtils.lerp(-2, -8, localT);
        g.position.y = CRUISE_ALTITUDE;
        g.rotation.z = THREE.MathUtils.lerp(-climbPitchAngle, 0, Math.min(localT * 3, 1));
        g.rotation.y = 0;
        break;
      }
      case "turn": {
        // Banking turn: roll into the turn and yaw around
        g.position.x = -8 + Math.sin(localT * Math.PI) * -2;
        g.position.z = Math.sin(localT * Math.PI) * 4;
        g.position.y = CRUISE_ALTITUDE;
        g.rotation.z = Math.sin(localT * Math.PI) * -0.5;
        g.rotation.y = THREE.MathUtils.lerp(0, Math.PI, localT);
        break;
      }
      case "descent": {
        g.position.x = THREE.MathUtils.lerp(-8, -2, localT);
        g.position.z = THREE.MathUtils.lerp(0, 0, localT);
        g.position.y = THREE.MathUtils.lerp(CRUISE_ALTITUDE, 0.5, localT);
        g.rotation.y = Math.PI;
        g.rotation.z = THREE.MathUtils.lerp(0, 0.15, Math.min(localT * 2, 1));
        break;
      }
      case "landing": {
        g.position.x = THREE.MathUtils.lerp(-2, 4, localT);
        g.position.y = THREE.MathUtils.lerp(0.5, 0, Math.min(localT * 2, 1));
        g.rotation.y = Math.PI;
        g.rotation.z = THREE.MathUtils.lerp(0.15, 0, Math.min(localT * 2, 1));
        break;
      }
      default:
        break;
    }

    // Only trigger a React state update when the phase actually changes,
    // to avoid re-rendering the label every single frame.
    const label = activePhase.charAt(0).toUpperCase() + activePhase.slice(1);
    setPhase((prev) => (prev === label ? prev : label));
  });

  return (
    <group ref={groupRef}>
      {children}
      <Html position={[0, 1.5, 0]} center distanceFactor={12}>
        <div
          style={{
            background: "rgba(0,0,0,0.7)",
            color: "white",
            padding: "4px 10px",
            borderRadius: "6px",
            fontFamily: "sans-serif",
            fontSize: "14px",
            whiteSpace: "nowrap"
          }}
        >
          {phase}
        </div>
      </Html>
    </group>
  );
}

// Simple ground/runway reference plane
function Ground() {
  return (
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.01, 0]}>
      <planeGeometry args={[60, 60]} />
      <meshStandardMaterial color="#2a2a2a" />
    </mesh>
  );
}

export default FlightPath;
export { Ground };
