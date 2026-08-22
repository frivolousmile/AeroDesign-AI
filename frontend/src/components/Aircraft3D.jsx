import * as THREE from "three";
import { Canvas } from "@react-three/fiber";
import { OrbitControls } from "@react-three/drei";
import FlightPath, { Ground } from "./FlightSimulation";

// Wing: tapered, swept, sticking out sideways (world Z axis)
function WingMesh({ wing }) {
  const halfSpan = wing.wingspan / 2;
  const root = wing.root_chord;
  const tip = wing.tip_chord;
  const sweep = wing.sweep_offset;

  const buildHalfWingShape = () => {
    const shape = new THREE.Shape();
    shape.moveTo(root / 2, 0);                 // root leading edge
    shape.lineTo(sweep + tip / 2, halfSpan);    // tip leading edge
    shape.lineTo(sweep - tip / 2, halfSpan);    // tip trailing edge
    shape.lineTo(-root / 2, 0);                 // root trailing edge
    shape.lineTo(root / 2, 0);
    return shape;
  };

  const extrudeSettings = { depth: 0.15, bevelEnabled: false };

  return (
    <group>
      {/* Right wing */}
      <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0]}>
        <extrudeGeometry args={[buildHalfWingShape(), extrudeSettings]} />
        <meshStandardMaterial color="white" side={THREE.DoubleSide} />
      </mesh>

      {/* Left wing (mirrored across the actual span axis) */}
      <mesh rotation={[Math.PI / 2, 0, 0]} scale={[1, -1, 1]} position={[0, 0, 0]}>
        <extrudeGeometry args={[buildHalfWingShape(), extrudeSettings]} />
        <meshStandardMaterial color="white" side={THREE.DoubleSide} />
      </mesh>
    </group>
  );
}

// Fuselage: nose cone + cabin cylinder + tapered tail cone.
// Nose sits at -X, tail sits at +X. All segments share the
// same rotation so they line up as one continuous body.
function FuselageMesh({ fuselage }) {
  const {
    fuselage_length,
    fuselage_radius,
    nose_length,
    cabin_length,
    tail_length,
    tail_tip_radius
  } = fuselage;

  const halfLength = fuselage_length / 2;

  const noseCenterX = -halfLength + nose_length / 2;
  const cabinCenterX = -halfLength + nose_length + cabin_length / 2;
  const tailCenterX = halfLength - tail_length / 2;

  const rot = [0, 0, Math.PI / 2];

  return (
    <group>
      {/* Nose cone - tapers to a point at the front (-X) */}
      <mesh rotation={rot} position={[noseCenterX, 0, 0]}>
        <coneGeometry args={[fuselage_radius, nose_length, 16]} />
        <meshStandardMaterial color="gray" />
      </mesh>

      {/* Cabin - constant diameter section */}
      <mesh rotation={rot} position={[cabinCenterX, 0, 0]}>
        <cylinderGeometry
          args={[fuselage_radius, fuselage_radius, cabin_length, 16]}
        />
        <meshStandardMaterial color="gray" />
      </mesh>

      {/* Tail cone - tapers down toward the back (+X) */}
      <mesh rotation={rot} position={[tailCenterX, 0, 0]}>
        <cylinderGeometry
          args={[fuselage_radius, tail_tip_radius, tail_length, 16]}
        />
        <meshStandardMaterial color="gray" />
      </mesh>
    </group>
  );
}

function AircraftModel({ geometry }) {
  if (!geometry) {
    return null;
  }

  const wing = geometry.wing;
  const fuselage = geometry.fuselage;
  const tail = geometry.tail;

  // Tail surfaces mount at the tail end of the fuselage (+X),
  // matching the tapered tail cone above.
  const tailMountX = fuselage.fuselage_length / 2;

  return (
    <group>

      {/* Fuselage */}
      <FuselageMesh fuselage={fuselage} />

      {/* Main Wing - mounted mid-fuselage */}
      <WingMesh wing={wing} />

      {/* Horizontal Tail - span on Z (sideways) */}
      <mesh position={[tailMountX, 0, 0]}>
        <boxGeometry
          args={[
            tail.horizontal_tail_area / tail.horizontal_tail_span,
            0.15,
            tail.horizontal_tail_span
          ]}
        />
        <meshStandardMaterial color="white" />
      </mesh>

      {/* Vertical Tail - height on Y (up) */}
      <mesh
        position={[
          tailMountX,
          tail.vertical_tail_height / 2,
          0
        ]}
      >
        <boxGeometry
          args={[1, tail.vertical_tail_height, 0.15]}
        />
        <meshStandardMaterial color="white" />
      </mesh>

    </group>
  );
}


function Aircraft3D({ geometry, performance, simulate }) {

  return (
    <div
      style={{
        width: "100%",
        height: "500px"
      }}
    >

      <Canvas
        camera={{
          position: [8, 5, 8],
          fov: 50
        }}
      >

        <ambientLight intensity={0.8} />

        <directionalLight
          position={[5, 5, 5]}
          intensity={2}
        />

        {simulate && <Ground />}

        {simulate && performance ? (
          <FlightPath performance={performance}>
            <AircraftModel geometry={geometry} />
          </FlightPath>
        ) : (
          <AircraftModel geometry={geometry} />
        )}

        <OrbitControls />

      </Canvas>

    </div>
  );
}


export default Aircraft3D;
