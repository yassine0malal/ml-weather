import { useState } from "react";
import { predictRain } from "../api";

const FIELDS = [
  { name: "rs", label: "Rayonnement solaire (W/m2)", step: 1 },
  { name: "rhavg", label: "Humidite moyenne (%)", step: 0.1 },
  { name: "rhmin", label: "Humidite minimale (%)", step: 0.1 },
  { name: "tmax", label: "Temperature maximale (deg C)", step: 0.1 },
  { name: "tmin", label: "Temperature minimale (deg C)", step: 0.1 },
  { name: "wsmax", label: "Vent maximal (m/s)", step: 0.1 },
];

export default function RainForm({ ranges = {}, threshold }) {
  const [values, setValues] = useState({
    rs: 70,
    rhavg: 85,
    rhmin: 65,
    tmax: 16,
    tmin: 9,
    wsmax: 3.5,
    date: new Date().toISOString().slice(0, 10),
  });
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) =>
    setValues((v) => ({ ...v, [e.target.name]: e.target.value }));

  const outOfRange = FIELDS.filter((f) => {
    const r = ranges[f.name];
    const v = Number(values[f.name]);
    return r && (v < r.min || v > r.max);
  });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const payload = {
        rs: Number(values.rs),
        rhavg: Number(values.rhavg),
        rhmin: Number(values.rhmin),
        tmax: Number(values.tmax),
        tmin: Number(values.tmin),
        wsmax: Number(values.wsmax),
        date: values.date,
      };
      setResult(await predictRain(payload));
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="card">
      <h2>Pluie</h2>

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
            step="any"
            value={values[f.name]}
            onChange={handleChange}
            required
          />
          {ranges[f.name] && (
            <small>
              plage d'entrainement : {ranges[f.name].min} a {ranges[f.name].max}
            </small>
          )}
        </label>
      ))}

      <button type="submit" disabled={loading}>
        {loading ? "Calcul..." : "Predire la pluie"}
      </button>

      {error && <p className="error">{error}</p>}

      {result && (
        <div className="result">
          <p className="value">{result.rain ? "Pluie" : "Sec"}</p>
          <p>Probabilite : {(result.probability * 100).toFixed(1)} %</p>
          {threshold !== undefined && <p>Seuil de decision : {threshold}</p>}
          {outOfRange.map((f) => (
            <p key={f.name} className="warning">
              {f.name} hors de la plage d'entrainement
            </p>
          ))}
        </div>
      )}
    </form>
  );
}
