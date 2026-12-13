import RainForm from "./RainForm";
import TemperatureForm from "./TemperatureForm";
import { ArrowIcon, CalendarIcon, ChartIcon, CheckIcon, SunIcon } from "./icons";

const num = (value, digits = 2) =>
  Number.isFinite(value) ? value.toFixed(digits).replace(".", ",") : "—";

function Unavailable({ title, command }) {
  return (
    <article className="model-form model-form-empty">
      <h2>{title}</h2>
      <p>Le modèle n’est pas disponible. Entraînez-le d’abord :</p>
      <code>{command}</code>
    </article>
  );
}

export default function PredictPage({ models, loading, error, onRetry, onNavigate }) {
  const temperature = models?.temperature;
  const rain = models?.rain;
  const metrics = temperature?.metrics ?? { r2: 0.8575, mae: 1.697 };
  const rainMetrics = rain?.metrics ?? { f1: 0.6909, roc_auc: 0.9328 };

  return (
    <main>
      <section className="predict-hero">
        <div className="container predict-hero-inner">
          <button className="back-link" type="button" onClick={() => onNavigate("landing", "top")}>
            <ArrowIcon className="back-icon" />
            Retour à l’accueil
          </button>
          <p className="eyebrow eyebrow-accent">Prédiction</p>
          <h1>Deux modèles, une page.</h1>
          <p className="predict-lead">
            Entrez les mesures du jour. Chaque modèle renvoie sa valeur estimée et ses limites.
          </p>
        </div>
      </section>

      <section className="section predict-section">
        <div className="container">
          {loading && <p className="notice">Chargement des modèles…</p>}

          {error && (
            <div className="notice notice-error" role="alert">
              <p>{error}</p>
              <button className="btn btn-outline btn-small" type="button" onClick={onRetry}>
                Réessayer
              </button>
            </div>
          )}

          <div className="predict-grid">
            {temperature?.available === false ? (
              <Unavailable title="Température" command="python -m src.temperature.train" />
            ) : (
              <TemperatureForm ranges={temperature?.input_ranges} />
            )}

            {rain?.available === false ? (
              <Unavailable title="Risque de pluie" command="python -m src.rain.train" />
            ) : (
              <RainForm ranges={rain?.input_ranges} threshold={rain?.threshold} />
            )}
          </div>

          <div className="predict-notes">
            <article>
              <span className="note-icon" aria-hidden="true">
                <CheckIcon />
              </span>
              <h3>Plage d’entraînement</h3>
              <p>Si une mesure sort de la plage connue, un avertissement s’affiche.</p>
            </article>
            <article>
              <span className="note-icon" aria-hidden="true">
                <CalendarIcon />
              </span>
              <h3>Effet de la date</h3>
              <p>La date place la journée dans le cycle saisonnier. Le jour et le mois comptent.</p>
            </article>
            <article>
              <span className="note-icon" aria-hidden="true">
                <ChartIcon />
              </span>
              <h3>Lecture du score</h3>
              <p>Le risque de pluie est une probabilité. Le seuil de décision est indiqué.</p>
            </article>
          </div>

          <div className="model-facts">
            <article className="fact-card">
              <span className="fact-icon warm" aria-hidden="true">
                <SunIcon />
              </span>
              <h3>Température</h3>
              <p>Régression linéaire · R² {num(metrics.r2)}</p>
              <p>Erreur moyenne ± {num(metrics.mae)} °C</p>
            </article>
            <article className="fact-card">
              <span className="fact-icon teal" aria-hidden="true">
                <ChartIcon />
              </span>
              <h3>Pluie</h3>
              <p>Classification · F1 {num(rainMetrics.f1)}</p>
              <p>ROC-AUC {num(rainMetrics.roc_auc)}</p>
            </article>
            <article className="fact-card">
              <span className="fact-icon violet" aria-hidden="true">
                <CheckIcon />
              </span>
              <h3>Données</h3>
              <p>Station BERKANE</p>
              <p>Entraînement : 2018 — 2024</p>
            </article>
          </div>
        </div>
      </section>
    </main>
  );
}
