import unittest
import sea_level_predictor as slp
import pandas as pd

class TestSeaLevelPredictor(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.df = slp.get_data()

    def test_data_loaded(self):
        self.assertFalse(self.df.empty)
        self.assertIn('Year', self.df.columns)
        self.assertIn('CSIRO Adjusted Sea Level', self.df.columns)

    def test_draw_plot(self):
        fig = slp.draw_plot(self.df.copy())
        self.assertIsNotNone(fig)

if __name__ == "__main__":
    unittest.main()
