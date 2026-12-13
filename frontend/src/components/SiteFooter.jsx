import { SunIcon } from "./icons";
import logoMark from "../assets/logo-mark.png";

export default function SiteFooter({ onNavigate }) {
  return (
    <footer className="site-footer">
      <span className="footer-blob" aria-hidden="true" />

      <div className="container footer-grid">
        <div className="footer-brand">
          <p className="footer-logo">
            <img className="footer-mark" src={logoMark} alt="" aria-hidden="true" />
            Ta9si<span className="brand-dot">.</span>
          </p>
          <p className="footer-desc">
            La météo de Berkane, estimée par deux modèles entraînés sur six ans de mesures.
          </p>
        </div>

        <div className="footer-col">
          <h3>Modèles</h3>
          <button type="button" onClick={() => onNavigate("predict")}>Température</button>
          <button type="button" onClick={() => onNavigate("predict")}>Risque de pluie</button>
          <button type="button" onClick={() => onNavigate("landing", "metrics")}>Métriques</button>
        </div>

        <div className="footer-col">
          <h3>Projet</h3>
          <a href="http://127.0.0.1:8000/docs" target="_blank" rel="noreferrer">Documentation API</a>
          <button type="button" onClick={() => onNavigate("landing", "how")}>Fonctionnement</button>
          <button type="button" onClick={() => onNavigate("landing", "trust")}>Résultats</button>
        </div>

        <div className="footer-col">
          <h3>Contact</h3>
          <a href="http://127.0.0.1:8000/health" target="_blank" rel="noreferrer">État de l’API</a>
          <button type="button" onClick={() => onNavigate("predict")}>Page de prédiction</button>
          <span className="footer-note">Station BERKANE</span>
        </div>

        <div className="footer-links">
          <span className="footer-badge">API v1.0.0</span>
          <span className="footer-badge">FastAPI + React</span>
          <span className="footer-badge">2026</span>
        </div>
      </div>

      <p className="copyright">© 2026 Ta9si · Projet météo, station de Berkane.</p>

      <span className="footer-sun" aria-hidden="true">
        <SunIcon />
      </span>
    </footer>
  );
}
