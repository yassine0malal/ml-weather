# Contrat des modeles

Le contrat de reference est `README.md` (sections 3 a 9). Ce fichier ne duplique
pas les regles : il existe seulement pour eviter deux versions differentes.

- `temperature` : Equipe A, regression, cible `tavg`.
- `rain` : Equipe B, classification, cible `prcp > 0.2 mm`.
- Une seule API (`src/api/`) et un seul frontend (`frontend/`).
- Donnees : `data/raw/BERKANE_daily_qc_gapfilled.csv`, jamais modifie.
- Decision du seuil pluie : `metadata.json["threshold"]`, jamais en dur dans le code.

Voir `README.md` pour les responsabilites, le decoupage temporel, les metriques
et les limites.
