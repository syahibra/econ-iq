import unittest

from econ_iq import advise, loss_bonus


class LossBonusTests(unittest.TestCase):
    def test_bonus_climbs_then_caps(self):
        self.assertEqual([loss_bonus(n) for n in range(6)], [1400, 1900, 2400, 2900, 3400, 3400])

    def test_negative_streak_is_treated_as_zero(self):
        self.assertEqual(loss_bonus(-3), 1400)


class AdviceTests(unittest.TestCase):
    def test_pistol_rounds(self):
        self.assertEqual(advise(800, 0, 1, "T")["buy"], "pistol")
        self.assertEqual(advise(800, 0, 13, "CT")["buy"], "pistol")

    def test_full_buy(self):
        self.assertEqual(advise(5000, 0, 5, "CT")["buy"], "full")

    def test_save_when_loss_bonus_reaches_full_buy(self):
        result = advise(3200, 1, 6, "T")
        self.assertEqual(result["buy"], "eco")
        self.assertEqual(result["if_lose"], 5100)

    def test_half_buy_when_saving_falls_short(self):
        self.assertEqual(advise(3200, 0, 6, "T")["buy"], "half")

    def test_force_buy(self):
        self.assertEqual(advise(2000, 0, 6, "T")["buy"], "force")

    def test_eco(self):
        self.assertEqual(advise(1000, 0, 6, "T")["buy"], "eco")

    def test_money_is_capped(self):
        self.assertEqual(advise(15000, 0, 6, "CT")["if_win"], 16000)

    def test_team_money_is_five_players(self):
        self.assertEqual(advise(4000, 0, 6, "CT")["team_money"], 20000)

    def test_ct_full_buy_mentions_kit(self):
        self.assertIn("defuse kit", advise(5000, 0, 5, "CT")["reason"])

    def test_bad_input_raises(self):
        with self.assertRaises(ValueError):
            advise(-1, 0, 5, "T")
        with self.assertRaises(ValueError):
            advise(1000, 0, 5, "X")
        with self.assertRaises(ValueError):
            advise(1000, 0, 0, "T")


if __name__ == "__main__":
    unittest.main()
