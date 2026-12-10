from app import run_app

REFLECTION_PROMPT = (
    """
    Use run_sql_reflection to get total sales by color.
    Then use matplotlib (with matplotlib.use('Agg')) to save 'reflection_comparison.png' with two side-by-side bar charts:
    'Initial Output (v1)' on the left and 'Final Refined Output' on the right.
    Use distinct colors for each product color (black, blue, green, red, white), add a horizontal line at y=0 on both charts,
    format y-axis numbers with commas, rotate x-axis labels 30 degrees, add clear axis titles, 
    and create a legend with one colored swatch per product color. Call plt.tight_layout() and plt.savefig('reflection_comparison.png').
    """
)

if __name__ == "__main__":
    run_app(REFLECTION_PROMPT)