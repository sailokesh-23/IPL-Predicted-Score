from __future__ import annotations

from flask import Flask, render_template, request

from predictor import MatchState, TEAMS, predict_score, prediction_band


app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html", teams=TEAMS)


@app.post("/predict")
def predict():
    try:
        state = MatchState(
            batting_team=request.form["batting-team"],
            bowling_team=request.form["bowling-team"],
            overs=float(request.form["overs"]),
            runs=int(request.form["runs"]),
            wickets=int(request.form["wickets"]),
            runs_in_prev_5=int(request.form["runs_in_prev_5"]),
            wickets_in_prev_5=int(request.form["wickets_in_prev_5"]),
        )
        score = predict_score(state)
        lower_limit, upper_limit = prediction_band(score)
        return render_template(
            "result.html",
            score=score,
            lower_limit=lower_limit,
            upper_limit=upper_limit,
            state=state,
        )
    except (KeyError, TypeError, ValueError) as exc:
        return render_template("index.html", teams=TEAMS, error=str(exc)), 400


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
