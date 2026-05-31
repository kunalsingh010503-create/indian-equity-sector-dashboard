import yfinance as yf
import pandas as pd
import streamlit as st
import datetime


TICKERS = {
    "NIFTY 50": "^NSEI",
    "NIFTY Bank": "^NSEBANK",
    "NIFTY IT": "^CNXIT",
    "NIFTY Pharma": "^CNXPHARMA",
    "NIFTY FMCG": "^CNXFMCG",
    "NIFTY Auto": "^CNXAUTO"
}

@st.cache_data(ttl=3600)
def fetch_data(start_date, end_date=None):
    """
    Fetches historical adjusted close prices for NIFTY 50 and key sector indices.
    """
    if end_date is None:
        end_date = datetime.date.today().strftime('%Y-%m-%d')
        
    tickers_list = list(TICKERS.values())
    

    data = yf.download(tickers_list, start=start_date, end=end_date)
    
    if isinstance(data.columns, pd.MultiIndex):
        if 'Adj Close' in data.columns.levels[0]:
            df = data['Adj Close']
        else:
            df = data['Close']
    else:
        df = data
        

    inv_tickers = {v: k for k, v in TICKERS.items()}
    df = df.rename(columns=inv_tickers)
    

    df = df.dropna(how='all')
    df = df.ffill()
    
    return df

@st.cache_data
def get_historical_data_for_period(period="5y"):
    """
    Fetches a standard trailing period for the dashboard.
    Valid periods: 1mo, 3mo, 6mo, 1y, 3y, 5y, 10y, ytd, max
    """
    tickers_list = list(TICKERS.values())
    data = yf.download(tickers_list, period=period)
    
    if isinstance(data.columns, pd.MultiIndex):
        if 'Adj Close' in data.columns.levels[0]:
            df = data['Adj Close']
        else:
            df = data['Close']
    else:
        df = data
        
    inv_tickers = {v: k for k, v in TICKERS.items()}
    df = df.rename(columns=inv_tickers)
    df = df.dropna(how='all')
    df = df.ffill()
    
    return df
