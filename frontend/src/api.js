const BASE = import.meta.env.VITE_API_URL ?? "/api";

async function request(path, options = {}) {
  let res;
  try {
    res = await fetch(`${BASE}${path}`, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });
  } catch {
    throw new Error("API injoignable. Vérifiez que FastAPI tourne sur le port 8000.");
  }

  const data = await res.json().catch(() => null);
  if (!res.ok) {
    const detail = data?.detail;
    const message = Array.isArray(detail)
      ? detail.map((d) => `${d.loc?.slice(-1)[0]} : ${d.msg}`).join(" · ")
      : detail || `Erreur ${res.status}`;
    throw new Error(message);
  }
  return data;
}

export const getModels = () => request("/models");

export const predictTemperature = (payload) =>
  request("/predict/temperature", { method: "POST", body: JSON.stringify(payload) });

export const predictRain = (payload) =>
  request("/predict/rain", { method: "POST", body: JSON.stringify(payload) });