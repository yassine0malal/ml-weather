import logoMark from "../assets/logo-mark.png";

export default function SiteHeader({ page, onNavigate }) {
  return (
    <header className="site-header">
      <div className="container header-inner">
        <button className="brand" type="button" onClick={() => onNavigate("landing", "top")}>
          <span className="brand-mark" aria-hidden="true">
            <img src={logoMark} alt="" />
          </span>
          <span>
            Ta9si<span className="brand-dot">.</span>
          </span>
        </button>

        <nav className="nav" aria-label="Navigation principale">
          <button type="button" className="nav-link" onClick={() => onNavigate("landing", "top")}>
            Accueil
          </button>
          <button type="button" className="nav-link" onClick={() => onNavigate("landing", "services")}>
            Services
          </button>
          <button type="button" className="nav-link" onClick={() => onNavigate("landing", "models")}>
            Modèles
          </button>
          <button
            type="button"
            className={page === "predict" ? "nav-link is-current" : "nav-link"}
            onClick={() => onNavigate("predict")}
          >
            Prédiction
          </button>
        </nav>

        <button className="btn btn-outline header-cta" type="button" onClick={() => onNavigate("predict")}>
          Prédire
        </button>
      </div>
    </header>
  );
}
