from __future__ import annotations

import argparse

from predictor import MatchState, predict_score, prediction_band


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Predict an IPL first innings score.")
    parser.add_argument("--batting-team", required=True)
    parser.add_argument("--bowling-team", required=True)
    parser.add_argument("--overs", required=True, type=float)
    parser.add_argument("--runs", required=True, type=int)
    parser.add_argument("--wickets", required=True, type=int)
    parser.add_argument("--runs-in-prev-5", required=True, type=int)
    parser.add_argument("--wickets-in-prev-5", required=True, type=int)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    score = predict_score(
        MatchState(
            batting_team=args.batting_team,
            bowling_team=args.bowling_team,
            overs=args.overs,
            runs=args.runs,
            wickets=args.wickets,
            runs_in_prev_5=args.runs_in_prev_5,
            wickets_in_prev_5=args.wickets_in_prev_5,
        )
    )
    lower, upper = prediction_band(score)
    print(f"Predicted first innings score: {score}")
    print(f"Expected range: {lower} - {upper}")


if __name__ == "__main__":
    main()
