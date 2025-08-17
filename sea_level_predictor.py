import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def get_data(filename='epa-sea-level.csv'):
    """Load and return the EPA sea level data."""
    df = pd.read_csv(filename)
    return df

def draw_plot(df):
    """Create scatter plot and lines of best fit."""
    fig, ax = plt.subplots(figsize=(12,6))
    
    # Scatter plot
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], label='Data')

    # Line of best fit: all years
    slope, intercept, _, _, _ = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_all = pd.Series(range(df['Year'].min(), 2051))
    ax.plot(years_all, intercept + slope * years_all, color='red', label='Fit: all years')

    # Line of best fit: 2000 onward
    df_recent = df[df['Year'] >= 2000]
    slope2, intercept2, _, _, _ = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = pd.Series(range(2000, 2051))
    ax.plot(years_recent, intercept2 + slope2 * years_recent, color='green', label='Fit: 2000 onward')

    # Labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    ax.legend()

    fig.tight_layout()
    return fig
