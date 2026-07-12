import API from "../services/api";
import { useState } from "react";

function PredictionForm() {

  const [formData, setFormData] = useState({
    source: "",
    destination: "",
    distance_km: "",
    travelers: "",
    days: "",
    transport: "",
    hotel_type: "",
    season: "",
  });

  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {

    e.preventDefault();

    try {

      setLoading(true);

      const response = await API.post("/predict", {

        source: formData.source,
        destination: formData.destination,
        distance_km: Number(formData.distance_km),
        travelers: Number(formData.travelers),
        days: Number(formData.days),
        transport: formData.transport,
        hotel_type: formData.hotel_type,
        season: formData.season,

      });

      setPrediction(response.data.predicted_cost);

    } catch (error) {

      console.log(error);

      alert("Prediction Failed");

    } finally {

      setLoading(false);

    }

  };

  return (

    <div className="form-container">

      <h2>Trip Cost Prediction</h2>

      <form onSubmit={handleSubmit}>

        <input
          type="text"
          name="source"
          placeholder="Source"
          value={formData.source}
          onChange={handleChange}
          required
        />

        <input
          type="text"
          name="destination"
          placeholder="Destination"
          value={formData.destination}
          onChange={handleChange}
          required
        />

        <input
          type="number"
          name="distance_km"
          placeholder="Distance (KM)"
          value={formData.distance_km}
          onChange={handleChange}
          required
        />

        <input
          type="number"
          name="travelers"
          placeholder="Travelers"
          value={formData.travelers}
          onChange={handleChange}
          required
        />

        <input
          type="number"
          name="days"
          placeholder="Trip Days"
          value={formData.days}
          onChange={handleChange}
          required
        />

        <select
          name="transport"
          value={formData.transport}
          onChange={handleChange}
          required
        >
          <option value="">Transport</option>
          <option>Car</option>
          <option>Bus</option>
          <option>Train</option>
          <option>Flight</option>
        </select>

        <select
          name="hotel_type"
          value={formData.hotel_type}
          onChange={handleChange}
          required
        >
          <option value="">Hotel Type</option>
          <option>Budget</option>
          <option>Standard</option>
          <option>Luxury</option>
        </select>

        <select
          name="season"
          value={formData.season}
          onChange={handleChange}
          required
        >
          <option value="">Season</option>
          <option>Summer</option>
          <option>Winter</option>
          <option>Monsoon</option>
        </select>

        <button type="submit" disabled={loading}>
          {loading ? "Predicting..." : "Predict Trip Cost"}
        </button>

      </form>

      {prediction && (

        <div className="result-card">

          <h2>Estimated Trip Cost</h2>

          <h1>₹ {prediction}</h1>

        </div>

      )}

    </div>

  );

}

export default PredictionForm;