from app import run_app

REFLECTION_PROMPT = (
   """ 
    Call run_sql_reflection with the question: 'Calculate total sales (qty_delta * unit_price) by product category for sale transactions (action = \"sale\").' 
    Parse the actual values from both 'Initial Output (v1)' and 'Final Refined Output' returned by run_sql_reflection—do not query products.db directly or fabricate numbers. 
    Then use matplotlib (with matplotlib.use('Agg')) to save 'reflection_category_comparison.png' with two side-by-side bar charts: 
    'Initial Output (v1)' on the left and 'Final Refined Output' on the right. 
    Format y-axis numbers with commas, add clear axis titles, rotate x-axis labels 30 degrees, and call plt.tight_layout(). 
    Return a brief summary of what changed between v1 and the refined output.
    """
)

if __name__ == "__main__":
    run_app(REFLECTION_PROMPT)