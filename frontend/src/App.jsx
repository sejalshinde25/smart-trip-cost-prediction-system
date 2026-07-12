import PredictionForm from "./components/PredictionForm";
import History from "./components/History";
import "./App.css";

function App() {
  return (
    <div className="app">

      <header className="hero">
        <h1>🚗 Smart Trip Cost Prediction System</h1>

        <p>
          Predict your travel expenses using Machine Learning before you start
          your journey.
        </p>

        <button className="hero-btn">
          Predict Trip Cost
        </button>
      </header>

      {/* Prediction Form */}
      <PredictionForm />

      {/* Prediction History */}
      <History />

      {/* Features */}
      <section className="features">

        <div className="card">
          <h2>📍 Source & Destination</h2>
          <p>Enter your travel cities.</p>
        </div>

        <div className="card">
          <h2>💰 Trip Cost</h2>
          <p>Get estimated travel cost instantly.</p>
        </div>

        <div className="card">
          <h2>📊 Prediction History</h2>
          <p>View all previous predictions.</p>
        </div>

      </section>

    </div>
  );
}

export default App;