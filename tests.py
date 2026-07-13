import unittest

from predictor import MatchState, predict_score, prediction_band


class PredictorTests(unittest.TestCase):
    def test_predict_score_is_never_below_current_runs(self):
        state = MatchState(
            batting_team="Mumbai Indians",
            bowling_team="Chennai Super Kings",
            overs=12.4,
            runs=105,
            wickets=3,
            runs_in_prev_5=48,
            wickets_in_prev_5=1,
        )

        self.assertGreaterEqual(predict_score(state), state.runs)

    def test_same_team_is_rejected(self):
        state = MatchState(
            batting_team="Mumbai Indians",
            bowling_team="Mumbai Indians",
            overs=10.0,
            runs=80,
            wickets=2,
            runs_in_prev_5=40,
            wickets_in_prev_5=1,
        )

        with self.assertRaises(ValueError):
            predict_score(state)

    def test_prediction_band(self):
        self.assertEqual(prediction_band(180), (170, 185))


if __name__ == "__main__":
    unittest.main()
