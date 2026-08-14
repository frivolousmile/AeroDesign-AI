import { Canvas } from "@react-three/fiber";
import { OrbitControls } from "@react-three/drei";

function AircraftModel({ geometry }) {
  if (!geometry) {
    return null;
  }

  const wing = geometry.wing;
  const fuselage = geometry.fuselage;
  const tail = geometry.tail;

  return (
    <group>

      {/* Fuselage */}
      <mesh rotation={[0, 0, Math.PI / 2]}>
        <capsuleGeometry
          args={[
            0.5,
            fuselage.fuselage_length,
            8,
            16
          ]}
        />

        <meshStandardMaterial color="gray" />
      </mesh>


      {/* Main Wing */}
      <mesh>
        <boxGeometry
          args={[
            wing.wingspan,
            0.2,
            wing.average_chord
          ]}
        />

        <meshStandardMaterial color="white" />
      </mesh>


      {/* Horizontal Tail */}
      <mesh
        position={[
          -fuselage.fuselage_length / 2,
          0,
          0
        ]}
      >
        <boxGeometry
          args={[
            tail.horizontal_tail_span,
            0.15,
            tail.horizontal_tail_area /
              tail.horizontal_tail_span
          ]}
        />

        <meshStandardMaterial color="white" />
      </mesh>


      {/* Vertical Tail */}
      <mesh
        position={[
          -fuselage.fuselage_length / 2,
          tail.vertical_tail_height / 2,
          0
        ]}
      >
        <boxGeometry
          args={[
            1,
            tail.vertical_tail_height,
            0.15
          ]}
        />

        <meshStandardMaterial color="white" />
      </mesh>

    </group>
  );
}


function Aircraft3D({ geometry }) {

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

        <AircraftModel
          geometry={geometry}
        />

        <OrbitControls />

      </Canvas>

    </div>
  );
}


export default Aircraft3D;