import { useCallback, useEffect, useState } from "react";
import { getModels } from "./api";
import Landing from "./components/Landing";
import PredictPage from "./components/PredictPage";
import SiteHeader from "./components/SiteHeader";
import SiteFooter from "./components/SiteFooter";

export default function App() {
  const [page, setPage] = useState(() =>
    window.location.hash === "#/prediction" ? "predict" : "landing",
  );
  const [anchor, setAnchor] = useState(null);
  const [models, setModels] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const loadModels = useCallback(() => {
    setLoading(true);
    setError(null);
    return getModels()
      .then(setModels)
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    let active = true;
    getModels()
      .then((data) => {
        if (active) setModels(data);
      })
      .catch((e) => {
        if (active) setError(e.message);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, []);

  const navigate = useCallback((nextPage, target = null) => {
    window.history.replaceState(
      null,
      "",
      nextPage === "predict" ? "#/prediction" : "#/",
    );
    setPage(nextPage);
    setAnchor(target);
    window.scrollTo({ top: 0, behavior: "auto" });
  }, []);

  useEffect(() => {
    if (page !== "landing" || !anchor) return;
    const frame = requestAnimationFrame(() => {
      document.getElementById(anchor)?.scrollIntoView({ behavior: "smooth", block: "start" });
    });
    return () => cancelAnimationFrame(frame);
  }, [page, anchor]);

  return (
    <div className="site-shell">
      <SiteHeader page={page} onNavigate={navigate} />

      {page === "landing" ? (
        <Landing models={models} onNavigate={navigate} />
      ) : (
        <PredictPage
          models={models}
          loading={loading}
          error={error}
          onRetry={loadModels}
          onNavigate={navigate}
        />
      )}

      <SiteFooter onNavigate={navigate} />
    </div>
  );
}
