# AeroDesign-AI

### AI-Assisted Aircraft Design, Visualization, and Flight Simulation Dashboard

## 📌 Overview

AeroDesign-AI is a full-stack aircraft conceptual design tool. A user enters
basic aircraft and flight parameters, and the system runs them through a
real aerodynamic + geometry calculation pipeline, builds a parametric 3D
aircraft model, animates it through a full flight sequence, and can
generate and compare AI-assisted wing configuration recommendations.

```
Inputs → Aerodynamic Calculations → Aircraft Geometry → 3D Visualization → Flight Simulation
```

---

## 🚀 Features

- **Aircraft design calculator** — wing loading, aspect ratio, lift, drag,
  stall speed, rate of climb, and thrust-to-weight ratio from user-entered
  parameters
- **Parametric 3D geometry** — tapered/swept wing, multi-segment fuselage
  (nose cone / cabin / tail cone), horizontal and vertical tail surfaces,
  all generated from the calculated dimensions (not static models)
- **3D visualization** — interactive aircraft model rendered with Three.js
  / React Three Fiber
- **Flight simulation** — animated takeoff → climb → cruise → turn →
  descent → landing sequence, with timing and pitch driven by the
  aircraft's own rate of climb, velocity, stall speed, and
  thrust-to-weight ratio
- **AI design recommendation** — generates three candidate wing
  configurations for a target requirement (speed / balanced / efficiency
  focused) and recommends the best fit, using an induced-drag-aware
  lift-to-drag comparison
- **Save / load designs** — persist designs to a SQLite database and
  reload them later

---

## 🛠️ Tech Stack

### Backend
- Python, Flask, Flask-CORS
- SQLAlchemy + SQLite (aircraft design persistence)

### Frontend
- React, JavaScript / JSX, Vite
- Three.js, React Three Fiber, @react-three/drei (3D rendering and animation)

### Tooling
- VS Code, Git/GitHub, Postman, Chrome DevTools

---

## 📂 Project Structure

```text
AeroDesign-AI/
│
├── backend/
│   ├── app.py                     # Flask entry point, blueprint registration, DB init
│   ├── ai/
│   │   └── recommend_engine.py    # AI design comparison / recommendation logic
│   ├── calculations/              # Wing loading, lift, drag, stall speed, ROC, T/W
│   ├── geometry/                  # Wing, fuselage, tail parametric geometry
│   ├── models/
│   │   └── aircraft.py            # SQLAlchemy Aircraft model
│   └── routes/
│       ├── performance.py         # /calculate/* endpoints
│       ├── aircraft.py            # /aircraft CRUD endpoints
│       └── recommend.py           # /recommend/compare-designs endpoint
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx                # Tab navigation (Manual Design / AI Recommendation)
│   │   ├── Dashboard.css          # Dashboard layout/theme
│   │   └── components/
│   │       ├── AircraftInput.jsx        # Manual design form + results
│   │       ├── Aircraft3D.jsx           # 3D scene (wing/fuselage/tail meshes)
│   │       ├── FlightSimulation.jsx     # Animated flight phase logic
│   │       ├── DesignRecommendation.jsx # AI comparison form + results table
│   │       └── SavedDesigns.jsx         # Save/load/delete saved designs
│   └── package.json
│
├── docs/
└── README.md
```

---

## ⚙️ Setup & Running Locally

### Backend

```bash
cd backend
pip install flask flask-cors flask-sqlalchemy
python app.py
```

Runs on `http://127.0.0.1:5000`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Runs on `http://localhost:5173`.

Both servers need to be running at the same time for the app to work.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/calculate/design-aircraft` | Full performance + geometry calculation for one design |
| POST | `/recommend/compare-designs` | Generates and scores 3 candidate designs against a priority |
| POST | `/aircraft` | Save a design |
| GET | `/aircraft` | List saved designs |
| GET | `/aircraft/<id>` | Get one saved design |
| PUT | `/aircraft/<id>` | Update a saved design |
| DELETE | `/aircraft/<id>` | Delete a saved design |

---

## 📈 Project Status

All 6 planned development phases are complete:

1. ✅ Core aerodynamic calculations + input validation
2. ✅ Preliminary aircraft geometry + combined design API
3. ✅ Realistic parametric geometry (tapered/swept wing, multi-segment fuselage)
4. ✅ Animated flight simulation
5. ✅ AI design recommendation engine
6. ✅ Dashboard layout

### Known limitations
- Tail sizing uses fixed ratios rather than a tail volume coefficient method
- No CFD or real airfoil polar data — aerodynamics are preliminary-sizing-level estimates
- No automated test suite yet
- No landing gear, engine/propeller geometry, or airfoil-thickness cross-section on the 3D model

---

## 👩‍💻 Author

**Muskan**

Computer Science Engineering Student passionate about Artificial Intelligence and Aircraft Design.