import { useState } from "react";
import { predictRain } from "../api";
import { RainIcon } from "./icons";

const FIELDS = [
  { name: "rs", label: "Rayonnement solaire", unit: "W/m²", step: 1 },
  { name: "rhavg", label: "Humidité moyenne", unit: "%", step: 0.1 },
  { name: "rhmin", label: "Humidité minimale", unit: "%", step: 0.1 },
  { name: "tmax", label: "Température maximale", unit: "°C", step: 0.1 },
  { name: "tmin", label: "Température minimale", unit: "°C", step: 0.1 },
  { name: "wsmax", label: "Vent maximal", unit: "m/s", step: 0.1 },
];

const today = () => new Date().toISOString().slice(0, 10);

export default function RainForm({ ranges = {}, threshold }) {
  const [values, setValues] = useState({
    rs: 70,
    rhavg: 85,
    rhmin: 65,
    tmax: 16,
    tmin: 9,
    wsmax: 3.5,
    date: today(),
  });
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => setValues((v) => ({ ...v, [e.target.name]: e.target.value }));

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
      setResult(
        await predictRain({
          rs: Number(values.rs),
          rhavg: Number(values.rhavg),
          rhmin: Number(values.rhmin),
          tmax: Number(values.tmax),
          tmin: Number(values.tmin),
          wsmax: Number(values.wsmax),
          date: values.date,
        }),
      );
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const probability = result ? Math.round(result.probability * 100) : 0;
  const rainSoon = result
    ? result.probability >= (threshold ?? 0.5)
    : false;

  return (
    <form className="model-form" onSubmit={handleSubmit}>
      <header className="form-head">
        <span className="form-tag teal">
          <RainIcon />
          Classification
        </span>
        <h2>Risque de pluie</h2>
        <p>Six mesures et une date. Le modèle classe la journée : sèche ou pluvieuse.</p>
      </header>

      <div className="form-fields">
        <label className="field field-wide">
          <span className="field-label">Date</span>
          <input type="date" name="date" value={values.date} onChange={handleChange} required />
        </label>

        {FIELDS.map((f) => (
          <label className="field" key={f.name}>
            <span className="field-label">
              {f.label} <em>({f.unit})</em>
            </span>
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
                plage d’entraînement : {ranges[f.name].min} à {ranges[f.name].max}
              </small>
            )}
          </label>
        ))}
      </div>

      <button className="btn btn-primary btn-block" type="submit" disabled={loading}>
        {loading ? "Calcul…" : "Prédire la pluie"}
      </button>

      {error && (
        <p className="form-error" role="alert">
          {error}
        </p>
      )}

      {result && (
        <div className="result-panel" aria-live="polite">
          <p className="result-label">Probabilité de pluie</p>
          <p className="result-value">
            {probability} <span>%</span>
          </p>
          <span className={rainSoon ? "verdict is-rain" : "verdict is-dry"}>
            {result.rain ? "Journée pluvieuse" : "Journée sèche"}
          </span>
          <div className="progress result-progress">
            <span style={{ width: `${probability}%` }} />
          </div>
          {threshold !== undefined && (
            <p className="result-meta-line">Seuil de décision : {threshold}</p>
          )}
          {outOfRange.map((f) => (
            <p className="result-warning" key={f.name}>
              {f.label} hors de la plage d’entraînement
            </p>
          ))}
        </div>
      )}

      <p className="form-foot">Définition de la pluie : plus de 0,2 mm dans la journée.</p>
    </form>
  );
}
