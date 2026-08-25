import { useEffect, useState } from "react";

function SavedDesigns({ onLoad, refreshSignal }) {
  const [designs, setDesigns] = useState([]);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchDesigns = async () => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch("http://127.0.0.1:5000/aircraft");
      const data = await response.json();

      if (!response.ok) {
        setError(data.error || "Could not load saved designs.");
        return;
      }

      setDesigns(data.aircraft || []);

    } catch (err) {
      setError("Could not reach the backend. Is Flask running?");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  // Refetch whenever the parent signals a new save happened,
  // and once on first mount.
  useEffect(() => {
    fetchDesigns();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [refreshSignal]);

  const handleDelete = async (id) => {
    try {
      const response = await fetch(`http://127.0.0.1:5000/aircraft/${id}`, {
        method: "DELETE",
      });

      if (!response.ok) {
        const data = await response.json();
        setError(data.error || "Could not delete design.");
        return;
      }

      // Remove locally without waiting for a full refetch
      setDesigns((prev) => prev.filter((d) => d.id !== id));

    } catch (err) {
      setError("Could not reach the backend. Is Flask running?");
      console.error(err);
    }
  };

  return (
    <div>
      <h2>Saved Designs</h2>

      {error && <div className="error-banner">{error}</div>}

      {loading && designs.length === 0 && (
        <p style={{ color: "var(--text)" }}>Loading saved designs...</p>
      )}

      {!loading && designs.length === 0 && !error && (
        <p style={{ color: "var(--text)" }}>
          No designs saved yet. Design an aircraft and click "Save Design" to store it here.
        </p>
      )}

      {designs.length > 0 && (
        <table className="compare-table">
          <thead>
            <tr>
              <th>Name</th>
              <th>Manufacturer</th>
              <th>MTOW (kg)</th>
              <th>Wing Area (m²)</th>
              <th>Wingspan (m)</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            {designs.map((d) => (
              <tr key={d.id}>
                <td>{d.name}</td>
                <td>{d.manufacturer}</td>
                <td>{d.mtow}</td>
                <td>{d.wing_area}</td>
                <td>{d.wingspan}</td>
                <td>
                  <button className="btn-secondary" onClick={() => onLoad(d)}>
                    Load
                  </button>
                  {" "}
                  <button
                    className="btn-secondary"
                    style={{ color: "#ff6b6b", borderColor: "#ff6b6b" }}
                    onClick={() => handleDelete(d.id)}
                  >
                    Delete
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default SavedDesigns;
