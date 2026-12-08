import { useEffect, useState } from "react";
import { getModels } from "./api";
import RainForm from "./components/RainForm";
import TemperatureForm from "./components/TemperatureForm";

export default function App() {
  const [models, setModels] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    getModels().then(setModels).catch((e) => setError(e.message));
  }, []);

  const temperature = models?.temperature;
  const rain = models?.rain;

  return (
    <main>
      <h1>Weather ML : station BERKANE</h1>

      {error && <p className="error">{error}</p>}
      {!models && !error && <p>Chargement...</p>}

      <div className="cards">
        {temperature?.available && <TemperatureForm ranges={temperature.input_ranges} />}
        {rain?.available && (
          <RainForm ranges={rain.input_ranges} threshold={rain.threshold} />
        )}
      </div>

      {temperature && !temperature.available && (
        <p className="warning">
          Modele de temperature non entraine. Lancez : python -m src.temperature.train
        </p>
      )}
      {rain && !rain.available && (
        <p className="warning">
          Modele pluie non disponible. Lancez : python -m src.rain.train
        </p>
      )}
    </main>
  );
}
