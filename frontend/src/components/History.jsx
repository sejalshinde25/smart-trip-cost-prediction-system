import { useEffect, useState } from "react";
import API from "../services/api";

function History() {

  const [history, setHistory] = useState([]);

  const loadHistory = async () => {
    try {
      const response = await API.get("/history");
      setHistory(response.data);
    } catch (error) {
      console.log(error);
    }
  };

  const deleteRecord = async (id) => {

    if (!window.confirm("Delete this prediction?")) return;

    try {
      await API.delete(`/delete/${id}`);
      loadHistory();
    } catch (error) {
      console.log(error);
    }

  };

  useEffect(() => {
    loadHistory();
  }, []);

  return (

    <div className="history-container">

      <h2>Prediction History</h2>

      <table>

        <thead>

          <tr>

            <th>ID</th>
            <th>Source</th>
            <th>Destination</th>
            <th>Cost</th>
            <th>Action</th>

          </tr>

        </thead>

        <tbody>

          {history.map((item) => (

            <tr key={item.id}>

              <td>{item.id}</td>

              <td>{item.source}</td>

              <td>{item.destination}</td>

              <td>₹ {item.predicted_cost}</td>

              <td>

                <button
                  onClick={() => deleteRecord(item.id)}
                >
                  Delete
                </button>

              </td>

            </tr>

          ))}

        </tbody>

      </table>

    </div>

  );

}

export default History;