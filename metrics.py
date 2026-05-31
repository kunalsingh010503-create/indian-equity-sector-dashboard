import pandas as pd
import numpy as np

def calculate_returns(df):
    """Calculates cumulative returns from the start of the dataframe."""

    returns = (df / df.iloc[0]) * 100
    return returns

def calculate_relative_strength(df, benchmark="NIFTY 50"):
    """
    Calculates relative strength by dividing the sector index by the benchmark
    and normalizing to 100 at the start.
    """
    rs_df = pd.DataFrame(index=df.index)
    for col in df.columns:
        if col != benchmark:
            rs_df[col] = (df[col] / df[benchmark]) * 100

            if len(rs_df) > 0:
                rs_df[col] = (rs_df[col] / rs_df[col].iloc[0]) * 100
    return rs_df

def calculate_momentum(df, window=30):
    """
    Calculates rolling momentum (e.g., 30-day or 90-day return).
    """

    momentum = df.pct_change(periods=window) * 100
    return momentum

def calculate_drawdowns(df):
    """
    Calculates the drawdown series and maximum drawdown for each column.
    """
    roll_max = df.cummax()
    drawdown = (df - roll_max) / roll_max * 100
    
    max_drawdown = drawdown.min()
    return drawdown, max_drawdown

def calculate_correlation(df):
    """
    Calculates correlation matrix of daily returns.
    """
    daily_returns = df.pct_change().dropna()
    return daily_returns.corr()

def get_performance_summary(df):
    """
    Returns a summary dataframe of absolute performance metrics
    """
    if len(df) == 0:
        return pd.DataFrame()
        
    start_val = df.iloc[0]
    end_val = df.iloc[-1]
    
    total_return = ((end_val - start_val) / start_val) * 100
    
    daily_returns = df.pct_change().dropna()
    annualized_vol = daily_returns.std() * np.sqrt(252) * 100
    
    _, max_dd = calculate_drawdowns(df)
    
    summary = pd.DataFrame({
        "Total Return (%)": total_return,
        "Annualized Volatility (%)": annualized_vol,
        "Max Drawdown (%)": max_dd
    })
    
    return summary
