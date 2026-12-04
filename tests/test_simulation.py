import unittest
from bnqq_netcode.__main__ import Config, simulate

class SimulationTests(unittest.TestCase):
    def test_zero_loss_delivers_every_tick(self):
        result = simulate(Config(ticks=32, loss_percent=0))
        self.assertEqual(result["delivered"], 32)
        self.assertEqual(result["late_snapshots"], 0)

    def test_full_loss_delivers_nothing(self):
        result = simulate(Config(ticks=32, loss_percent=100))
        self.assertEqual(result["delivered"], 0)
        self.assertIsNone(result["average_render_age_ms"])

if __name__ == "__main__":
    unittest.main()
