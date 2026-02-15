import yfinance as yf
import pandas as pd

def fetch_stock_data(symbol: str, period: str = "max") -> pd.DataFrame:
    """
    Fetches historical stock data from Yahoo Finance.
    
    Args:
        symbol: Stock ticker (e.g., "TSLA", "2330.TW").
        period: Data period to fetch (default "max").
        
    Returns:
        DataFrame with columns Open, High, Low, Close, Volume.
    """
    ticker = yf.Ticker(symbol)
    df = ticker.history(period=period)
    
    # Ensure index is datetime and tz-aware (or handle appropriately)
    if df.empty:
        return df
        
    # Keep only necessary columns
    df = df[['Open', 'High', 'Low', 'Close', 'Volume']]
    return df

def get_current_price(symbol: str) -> float:
    """
    Fetches the current real-time price (or latest close).
    """
    ticker = yf.Ticker(symbol)
    # fast_info is faster for latest price
    try:
        price = ticker.fast_info['last_price']
        return price
    except:
        # Fallback
        df = ticker.history(period='1d')
        if not df.empty:
            return df['Close'].iloc[-1]
        return 0.0
