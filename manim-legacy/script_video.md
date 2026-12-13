# Script de la vidéo : votre moitié (≈ 5 minutes, 2 personnes)

Total de la vidéo : 10 min = votre modèle (5 min) + modèle de l'autre binôme (5 min).
Chacun parle ≈ 2 min 30. Adaptez les phrases avec vos mots : ce sont des squelettes.

## Membre A : ≈ 2 min 30

**0:00 - Introduction (30 s)** - *sur le notebook*
- Le problème : prédire la température moyenne journalière `tavg` à Berkane à partir du vent, de l'humidité, du rayonnement, de la pluie et de la saison.
- Modèle choisi : régression linéaire codée from scratch (pas de sklearn pour l'entraînement).

**0:30 - Scène 1 `DataFeatures` (45 s)**
- Les 6 variables d'entrée, la cible `tavg`.
- Pourquoi sin/cos du jour de l'année : un modèle linéaire ne comprend pas qu'un 31 décembre est proche d'un 1er janvier. Le cercle règle ça.
- Standardisation des 4 variables brutes ; séparation temporelle : train avant 2025, test à partir de 2025.

**1:15 - Scène 4 `GradientScene` (60 s)**
- On part de J, on dérive par rapport à θⱼ, on obtient la forme vectorielle `(1/m) Xᵀ(Xθ − y)`.
- Lier au code : c'est exactement la fonction `grad` du notebook.

**2:15 - Passage de relais à B (15 s)**

## Membre B : ≈ 2 min 30

**2:30 - Scène 2 `ModelScene` (40 s)**
- ŷ = Xθ. 7 poids : 6 variables + biais (colonne de 1).
- Lire 2 poids du tableau : « rs a un poids positif, donc plus de rayonnement, plus chaud ».

**3:10 - Scène 3 `CostScene` (40 s)**
- Erreur = ŷ − y, au carré, moyenne. On voit J diminuer quand la droite s'améliore.

**3:50 - Scène 5 `GradientDescentScene` (50 s)**
- Règle θ ← θ − α∇J, rôle du taux d'apprentissage (α = 0,1 chez nous).
- Montrer la vraie courbe de coût du notebook.

**4:40 - Scène 6 `EvaluationScene` + démo (20 s + démo)**
- R², RMSE, MAE (valeurs réelles). Dire en °C : « on se trompe en moyenne de X degrés ».
- Démo : appel de `predict_temp(...)` dans le notebook, résultat en direct.
- Limites : modèle linéaire, une seule station. Conclusion.

## Conseils d'enregistrement
- Enregistrer la voix à part, puis caler sur les clips manim (chaque scène dure 20-60 s ; ajouter `self.wait()` dans le code si vous parlez plus longtemps).
- Même micro / même niveau sonore pour tous.
- Chaque membre doit pouvoir expliquer TOUTES les formules (questions possibles).
