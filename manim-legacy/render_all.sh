#!/usr/bin/env bash
# Usage :
#   ./render_all.sh        -> aperçu rapide (480p, ~secondes)
#   ./render_all.sh hq     -> rendu final (1080p)
set -e
cd "$(dirname "$0")/manim"

if [ "$1" = "hq" ]; then Q="-qh"; else Q="-ql"; fi

manim $Q scene_data.py     DataFeatures
manim $Q scene_model.py    ModelScene
manim $Q scene_cost.py     CostScene
manim $Q scene_gradient.py GradientScene
manim $Q scene_descent.py  GradientDescentScene
manim $Q scene_eval.py     EvaluationScene

echo "Vidéos dans manim/media/videos/"
