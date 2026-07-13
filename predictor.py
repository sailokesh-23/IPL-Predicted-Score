"""IPL first innings score prediction helpers.

The reference project serves a pickled model through Flask. This module keeps
the scoring logic separate so the web app, CLI, and tests all use one path.
"""

from __future__ import annotations

from dataclasses import dataclass


TEAMS = [
    "Chennai Super Kings",
    "Delhi Daredevils",
    "Kings XI Punjab",
    "Kolkata Knight Riders",
    "Mumbai Indians",
    "Rajasthan Royals",
    "Royal Challengers Bangalore",
    "Sunrisers Hyderabad",
]


TEAM_STRENGTH = {
    "Chennai Super Kings": 7,
    "Delhi Daredevils": -3,
    "Kings XI Punjab": 1,
    "Kolkata Knight Riders": 3,
    "Mumbai Indians": 6,
    "Rajasthan Royals": 0,
    "Royal Challengers Bangalore": 5,
    "Sunrisers Hyderabad": 2,
}


@dataclass(frozen=True)
class MatchState:
    batting_team: str
    bowling_team: str
    overs: float
    runs: int
    wickets: int
    runs_in_prev_5: int
    wickets_in_prev_5: int


def validate_match_state(state: MatchState) -> None:
    if state.batting_team not in TEAMS:
        raise ValueError("Choose a valid batting team.")
    if state.bowling_team not in TEAMS:
        raise ValueError("Choose a valid bowling team.")
    if state.batting_team == state.bowling_team:
        raise ValueError("Batting and bowling teams must be different.")
    if not 5.0 <= state.overs <= 20.0:
        raise ValueError("Overs must be between 5 and 20 for this model.")
    if state.runs < 0:
        raise ValueError("Runs cannot be negative.")
    if not 0 <= state.wickets <= 10:
        raise ValueError("Wickets must be between 0 and 10.")
    if state.runs_in_prev_5 < 0:
        raise ValueError("Runs in previous 5 overs cannot be negative.")
    if not 0 <= state.wickets_in_prev_5 <= 10:
        raise ValueError("Wickets in previous 5 overs must be between 0 and 10.")


def predict_score(state: MatchState) -> int:
    """Return a practical first-innings final-score estimate.

    This heuristic mirrors the feature shape used in the reference Flask app:
    team one-hot features plus overs, current runs, wickets, recent runs, and
    recent wickets. It is intentionally transparent and can be replaced by a
    trained scikit-learn model later without changing the UI.
    """

    validate_match_state(state)

    balls_bowled = int(state.overs) * 6 + round((state.overs % 1) * 10)
    balls_remaining = max(0, 120 - balls_bowled)
    current_run_rate = state.runs / state.overs
    recent_run_rate = state.runs_in_prev_5 / 5

    momentum_rate = (current_run_rate * 0.6) + (recent_run_rate * 0.4)
    wicket_penalty = state.wickets * 1.2 + state.wickets_in_prev_5 * 2.0
    death_overs_boost = 1.08 if state.overs >= 15 else 1.0
    projected_remaining = (balls_remaining / 6) * momentum_rate * death_overs_boost

    batting_bonus = TEAM_STRENGTH[state.batting_team]
    bowling_pressure = TEAM_STRENGTH[state.bowling_team] * 0.45
    estimate = state.runs + projected_remaining + batting_bonus - bowling_pressure - wicket_penalty

    lower_bound = state.runs
    upper_bound = 260
    return int(round(max(lower_bound, min(estimate, upper_bound))))


def prediction_band(score: int) -> tuple[int, int]:
    return max(0, score - 10), score + 5
