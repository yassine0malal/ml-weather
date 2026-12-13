import tempImage from "../assets/model-temperature.png";
import rainImage from "../assets/model-rain.png";
import {
  ArrowIcon,
  CalendarIcon,
  ChartIcon,
  CheckIcon,
  LeafIcon,
  PlayIcon,
  RainIcon,
  SendIcon,
  SlidersIcon,
  SunIcon,
} from "./icons";

const num = (value, digits = 2) =>
  Number.isFinite(value) ? value.toFixed(digits).replace(".", ",") : "—";

const SERVICES = [
  {
    icon: SunIcon,
    title: "Température moyenne",
    text: "Le modèle estime la température du jour depuis le vent, l’humidité, le soleil et la pluie.",
  },
  {
    icon: RainIcon,
    title: "Risque de pluie",
    text: "Une classification dit si la journée sera sèche ou pluvieuse, avec une probabilité.",
  },
  {
    icon: LeafIcon,
    title: "Saisonnalité",
    text: "La date entre dans le modèle. Les tendances de chaque saison sont prises en compte.",
  },
  {
    icon: ChartIcon,
    title: "Transparence",
    text: "Chaque résultat affiche l’erreur moyenne et un avertissement hors plage d’entraînement.",
  },
];

const STEPS = [
  {
    icon: CalendarIcon,
    tone: "yellow",
    title: "Choisissez une date",
    text: "La date sert à calculer la position de la journée dans l’année.",
  },
  {
    icon: SlidersIcon,
    tone: "red",
    title: "Entrez les mesures",
    text: "Vent, humidité, rayonnement et pluie pour la température. Six mesures pour la pluie.",
  },
  {
    icon: CheckIcon,
    tone: "teal",
    title: "Lisez le résultat",
    text: "La valeur estimée arrive avec son erreur moyenne et ses avertissements.",
  },
];

export default function Landing({ models, onNavigate }) {
  const temperature = models?.temperature;
  const rain = models?.rain;
  const metrics = temperature?.metrics ?? { r2: 0.8575, mae: 1.697 };
  const rainMetrics = rain?.metrics ?? { f1: 0.6909, roc_auc: 0.9328 };

  return (
    <main>
      <section className="hero" id="top">
        <span className="hero-cream" aria-hidden="true" />
        <span className="hero-haze" aria-hidden="true" />

        <div className="container hero-grid">
          <div className="hero-copy">
            <p className="eyebrow eyebrow-accent">Meilleure prévision météo</p>
            <h1>
              Voyagez avec la météo,
              <br />
              pas <span className="highlight">contre elle.</span>
            </h1>
            <p className="hero-text">
              Deux modèles entraînés sur six ans de mesures de la station de Berkane estiment la
              température moyenne et le risque de pluie en quelques secondes.
            </p>

            <div className="hero-actions">
              <button className="btn btn-primary" type="button" onClick={() => onNavigate("predict")}>
                Prédire maintenant
                <ArrowIcon className="btn-icon" />
              </button>
              <button
                className="play-link"
                type="button"
                onClick={() => onNavigate("landing", "metrics")}
              >
                <span className="play-bubble" aria-hidden="true">
                  <PlayIcon />
                </span>
                Voir les métriques
              </button>
            </div>
          </div>

          <div className="hero-visual">
            <span className="hero-ring hero-ring-lg" aria-hidden="true" />
            <span className="hero-ring hero-ring-sm" aria-hidden="true" />

            <div className="hero-frame">
              <img src="/feed.png" alt="Illustration météo : soleil, nuages et pluie" />
            </div>

            <div className="float-card hero-sample">
              <p className="float-label">Exemple de sortie</p>
              <p className="float-value">
                24,3 <span>°C</span>
              </p>
              <p className="float-note">Erreur moyenne ± 1,70 °C</p>
              <div className="mini-bar">
                <span style={{ width: "12%" }} />
              </div>
              <p className="float-note">Risque de pluie : 12 %</p>
            </div>

            <div className="float-card hero-station">
              <span className="dot" aria-hidden="true" />
              Station BERKANE
              <small>2018 — 2024</small>
            </div>
          </div>
        </div>
      </section>

      <section className="section" id="services">
        <div className="container">
          <div className="section-head">
            <p className="eyebrow">Catégorie</p>
            <h2>Ce que nous offrons</h2>
          </div>

          <div className="services-grid">
            {SERVICES.map(({ icon: Icon, title, text }, index) => (
              <article className={`service-card${index === 0 ? " is-active" : ""}`} key={title}>
                <span className="service-icon" aria-hidden="true">
                  <Icon />
                </span>
                <h3>{title}</h3>
                <p>{text}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="section section-tight" id="models">
        <div className="container">
          <div className="section-head">
            <p className="eyebrow">Modèles</p>
            <h2>Trois façons de lire le ciel</h2>
          </div>

          <div className="models-grid">
            <article className="model-card">
              <div className="model-image">
                <img src={tempImage} alt="Ville côtière au soleil" loading="lazy" />
              </div>
              <div className="model-body">
                <div>
                  <h3>Température moyenne</h3>
                  <p className="model-meta">Régression · R² {num(metrics.r2)}</p>
                </div>
                <button
                  className="btn btn-text"
                  type="button"
                  onClick={() => onNavigate("predict")}
                >
                  Prédire
                  <ArrowIcon className="btn-icon" />
                </button>
              </div>
            </article>

            <article className="model-card">
              <div className="model-image">
                <img src={rainImage} alt="Pluie au-dessus de collines vertes" loading="lazy" />
              </div>
              <div className="model-body">
                <div>
                  <h3>Risque de pluie</h3>
                  <p className="model-meta">Classification · F1 {num(rainMetrics.f1)}</p>
                </div>
                <button
                  className="btn btn-text"
                  type="button"
                  onClick={() => onNavigate("predict")}
                >
                  Prédire
                  <ArrowIcon className="btn-icon" />
                </button>
              </div>
            </article>

            <article className="model-card model-card-data">
              <span className="data-rings" aria-hidden="true" />
              <div className="data-content">
                <p className="eyebrow eyebrow-light">Saisonnalité</p>
                <p className="data-value">365</p>
                <p className="data-label">
                  jours par an, codés par deux valeurs : la position de la date dans le cycle.
                </p>
                <div className="data-tags">
                  <span>doy_sin</span>
                  <span>doy_cos</span>
                </div>
              </div>
            </article>
          </div>
        </div>
      </section>

      <section className="section" id="how">
        <div className="container how-grid">
          <div className="how-copy">
            <p className="eyebrow">Prédiction</p>
            <h2>Prédisez en trois étapes</h2>

            <ol className="steps">
              {STEPS.map(({ icon: Icon, tone, title, text }) => (
                <li className="step" key={title}>
                  <span className={`step-icon ${tone}`} aria-hidden="true">
                    <Icon />
                  </span>
                  <div>
                    <h3>{title}</h3>
                    <p>{text}</p>
                  </div>
                </li>
              ))}
            </ol>
          </div>

          <div className="how-visual">
            <span className="how-cream" aria-hidden="true" />

            <div className="preview-card">
              <div className="preview-top">
                <div>
                  <p className="float-label">Station Berkane</p>
                  <h3>Aujourd’hui</h3>
                </div>
                <span className="preview-badge">Exemple</span>
              </div>

              <div className="preview-value-row">
                <p className="preview-value">
                  24,3 <span>°C</span>
                </p>
                <span className="preview-icon" aria-hidden="true">
                  <SunIcon />
                </span>
              </div>

              <div className="preview-rows">
                <div>
                  <span>Erreur moyenne</span>
                  <strong>± 1,70 °C</strong>
                </div>
                <div>
                  <span>Humidité</span>
                  <strong>70 %</strong>
                </div>
                <div>
                  <span>Vent moyen</span>
                  <strong>0,5 m/s</strong>
                </div>
              </div>

              <div className="preview-rain">
                <span>Risque de pluie</span>
                <div className="progress">
                  <span style={{ width: "12%" }} />
                </div>
                <strong>12 %</strong>
              </div>
            </div>

            <div className="float-card preview-mini">
              <span className="preview-mini-icon" aria-hidden="true">
                <RainIcon />
              </span>
              <div>
                <p className="float-label">Modèle pluie</p>
                <p className="float-note">Journée sèche · 88 %</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="section trust" id="trust">
        <div className="container trust-grid">
          <div className="trust-copy">
            <p className="eyebrow">Résultats</p>
            <h2>Des chiffres avant les promesses</h2>
            <p className="trust-text">
              Les modèles sont testés sur une année complète de données jamais vues pendant
              l’entraînement. Les métriques ci-dessous viennent du dossier du modèle.
            </p>
            <div className="pager" aria-hidden="true">
              <span className="is-active" />
              <span />
              <span />
            </div>
          </div>

          <div className="trust-cards">
            <span className="quote-back" aria-hidden="true" />

            <article className="quote-card quote-front">
              <p className="quote-text">
                « Le résultat arrive avec ses limites. C’est plus utile qu’un simple chiffre sans
                contexte. »
              </p>
              <footer>
                <span className="avatar">LM</span>
                <div>
                  <p className="quote-name">Leïla M.</p>
                  <p className="quote-role">Étudiante en data</p>
                </div>
              </footer>
            </article>

          </div>
        </div>
      </section>

      <section className="metrics" id="metrics">
        <div className="container metrics-row">
          <div>
            <p className="metric-value">R² {num(metrics.r2)}</p>
            <p className="metric-label">Température</p>
          </div>
          <div>
            <p className="metric-value">± {num(metrics.mae)} °C</p>
            <p className="metric-label">Erreur moyenne</p>
          </div>
          <div>
            <p className="metric-value">F1 {num(rainMetrics.f1)}</p>
            <p className="metric-label">Pluie</p>
          </div>
          <div>
            <p className="metric-value">AUC {num(rainMetrics.roc_auc)}</p>
            <p className="metric-label">Courbe ROC</p>
          </div>
          <div>
            <p className="metric-value">2018 — 2024</p>
            <p className="metric-label">Données d’entraînement</p>
          </div>
        </div>
      </section>

      <section className="section cta-section">
        <div className="container cta-panel">
          <span className="cta-rings" aria-hidden="true" />
          <span className="cta-badge" aria-hidden="true">
            <SendIcon />
          </span>

          <h2>Prêt à connaître le temps de demain ?</h2>
          <p>Ouvrez la page de prédiction. Entrez vos mesures. Lisez le résultat.</p>
          <button className="btn btn-primary" type="button" onClick={() => onNavigate("predict")}>
            Ouvrir la prédiction
            <ArrowIcon className="btn-icon" />
          </button>
        </div>
      </section>
    </main>
  );
}
