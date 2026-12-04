import { useEffect, useState } from "react";
import { getModels } from "./api";
import TemperatureForm from "./components/TemperatureForm";

export default function App() {
  const [models, setModels] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    getModels().then(setModels).catch((e) => setError(e.message));
  }, []);

  const temperature = models?.temperature;

  return (
    <main>
      <h1>Weather ML : station BERKANE</h1>

      {error && <p className="error">{error}</p>}
      {!models && !error && <p>Chargement...</p>}

      {temperature?.available && <TemperatureForm ranges={temperature.input_ranges} />}
      {temperature && !temperature.available && (
        <p className="warning">
          Modèle de température non entraîné. Lancez : python -m src.temperature.train
        </p>
      )}
    </main>
  );
}