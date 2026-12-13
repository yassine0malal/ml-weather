import { useState } from "react";
import { predictTemperature } from "../api";
import { SunIcon } from "./icons";

const FIELDS = [
  { name: "rs", label: "Rayonnement solaire", unit: "W/m²", step: 1 },
  { name: "rhavg", label: "Humidité moyenne", unit: "%", step: 0.1 },
  { name: "wsavg", label: "Vent moyen", unit: "m/s", step: 0.1 },
  { name: "prcp", label: "Pluie", unit: "mm", step: 0.1 },
];

const today = () => new Date().toISOString().slice(0, 10);

export default function TemperatureForm({ ranges = {} }) {
  const [values, setValues] = useState({
    rs: 150,
    rhavg: 70,
    wsavg: 0.5,
    prcp: 0,
    date: today(),
  });
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => setValues((v) => ({ ...v, [e.target.name]: e.target.value }));

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      setResult(
        await predictTemperature({
          rs: Number(values.rs),
          rhavg: Number(values.rhavg),
          wsavg: Number(values.wsavg),
          prcp: Number(values.prcp),
          date: values.date,
        }),
      );
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <form className="model-form" onSubmit={handleSubmit}>
      <header className="form-head">
        <span className="form-tag warm">
          <SunIcon />
          Régression
        </span>
        <h2>Température moyenne</h2>
        <p>Quatre mesures et une date. Le modèle renvoie la température moyenne du jour.</p>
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
        {loading ? "Calcul…" : "Prédire la température"}
      </button>

      {error && (
        <p className="form-error" role="alert">
          {error}
        </p>
      )}

      {result && (
        <div className="result-panel" aria-live="polite">
          <p className="result-label">Température estimée</p>
          <p className="result-value">
            {result.tavg} <span>{result.unit}</span>
          </p>
          <div className="result-meta">
            <span>Erreur moyenne ± {result.expected_error} {result.unit}</span>
            <span>Version {result.model_version}</span>
          </div>
          {result.warnings?.map((w) => (
            <p className="result-warning" key={w}>
              {w}
            </p>
          ))}
        </div>
      )}

      <p className="form-foot">Modèle testé sur les données 2025.</p>
    </form>
  );
}
