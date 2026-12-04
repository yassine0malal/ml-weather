import { useState } from "react";
import { predictTemperature } from "../api";

const FIELDS = [
  { name: "rs", label: "Rayonnement solaire (rs)", step: 1 },
  { name: "rhavg", label: "Humidité moyenne (%)", step: 0.1 },
  { name: "wsavg", label: "Vent moyen (wsavg)", step: 0.1 },
  { name: "prcp", label: "Pluie (mm)", step: 0.1 },
];

export default function TemperatureForm({ ranges = {} }) {
  const [values, setValues] = useState({
    rs: 150,
    rhavg: 70,
    wsavg: 0.5,
    prcp: 0,
    date: new Date().toISOString().slice(0, 10),
  });
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) =>
    setValues((v) => ({ ...v, [e.target.name]: e.target.value }));

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const payload = {
        rs: Number(values.rs),
        rhavg: Number(values.rhavg),
        wsavg: Number(values.wsavg),
        prcp: Number(values.prcp),
        date: values.date,
      };
      setResult(await predictTemperature(payload));
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="card">
      <h2>Température moyenne</h2>

      <label>
        Date
        <input type="date" name="date" value={values.date} onChange={handleChange} required />
      </label>

      {FIELDS.map((f) => (
        <label key={f.name}>
          {f.label}
          <input
            type="number"
            name={f.name}
            step={f.step}
            min={ranges[f.name]?.min}
            max={ranges[f.name]?.max}
            value={values[f.name]}
            onChange={handleChange}
            required
          />
          {ranges[f.name] && (
            <small>
              plage d'entraînement : {ranges[f.name].min} à {ranges[f.name].max}
            </small>
          )}
        </label>
      ))}

      <button type="submit" disabled={loading}>
        {loading ? "Calcul..." : "Prédire"}
      </button>

      {error && <p className="error">{error}</p>}

      {result && (
        <div className="result">
          <p className="value">
            {result.tavg} {result.unit}
          </p>
          <p>Erreur moyenne attendue : ± {result.expected_error} {result.unit}</p>
          {result.warnings.map((w) => (
            <p key={w} className="warning">{w}</p>
          ))}
        </div>
      )}
    </form>
  );
}