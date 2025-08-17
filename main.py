import sea_level_predictor as slp

# Load data
df = slp.get_data('epa-sea-level.csv')

# Generate plot
fig = slp.draw_plot(df)
fig.show()  # Display plot

# Run tests only when executed directly
if __name__ == "__main__":
    import unittest
    unittest.defaultTestLoader.discover('.', pattern='test_module.py')
    unittest.main(module=None, exit=False)
