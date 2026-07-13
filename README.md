# IPL First Innings Score Predictor

A small Python + Flask app for predicting an IPL first innings score from the
same match-state inputs used by the reference project:

- batting team
- bowling team
- current overs
- current runs
- current wickets
- runs scored in the previous 5 overs
- wickets lost in the previous 5 overs

Reference: [anujvyas/IPL-First-Innings-Score-Prediction-Deployment](https://github.com/anujvyas/IPL-First-Innings-Score-Prediction-Deployment)

## Run the Web App

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

## Run From the Command Line

```powershell
python cli.py `
  --batting-team "Mumbai Indians" `
  --bowling-team "Chennai Super Kings" `
  --overs 12.4 `
  --runs 105 `
  --wickets 3 `
  --runs-in-prev-5 48 `
  --wickets-in-prev-5 1
```

## Model Note

The reference repo deploys a pickled machine-learning model. This version keeps
the interface and feature layout but uses a transparent heuristic predictor in
`predictor.py`, so the project works without a bundled binary model file. You
can later replace `predict_score` with a scikit-learn model loaded from a `.pkl`
file if you train one on ball-by-ball IPL data.
