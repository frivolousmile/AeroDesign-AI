import AircraftInput from "./components/AircraftInput"
import Aircraft3D from "./components/Aircraft3D";

function App() {
  return (
    <div>
      <h1>AeroDesign-AI</h1>
      <p>Aircraft Design Dashboard</p>

      <AircraftInput />
      <Aircraft3D />
      
    </div>
  )
}

export default App