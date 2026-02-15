import pandas as pd
import pandas_ta as ta
import numpy as np

def generate_signals(df: pd.DataFrame) -> list[dict]:
    """
    Analyzes historical stock data and generates trading signals with explanations.
    
    Args:
        df: DataFrame with columns ['Open', 'High', 'Low', 'Close', 'Volume'] and DatetimeIndex.
    
    Returns:
        List of dictionaries containing executed signals.
    """
    # Ensure we have enough data
    if len(df) < 60:
        return []

    # Calculate Indicators
    # 1. Moving Averages
    df['SMA_20'] = ta.sma(df['Close'], length=20)
    df['SMA_60'] = ta.sma(df['Close'], length=60)
    
    # 2. RSI (Relative Strength Index)
    df['RSI'] = ta.rsi(df['Close'], length=14)
    
    # 3. Bollinger Bands
    bbands = ta.bbands(df['Close'], length=20, std=2)
    # pandas-ta returns specific column names, robustly fetching them:
    # BBL_20_2.0, BBM_20_2.0, BBU_20_2.0, BBB_20_2.0, BBP_20_2.0
    df['BB_UPPER'] = bbands['BBU_20_2.0']
    df['BB_LOWER'] = bbands['BBL_20_2.0']

    # 4. KD (Stochastic Oscillator)
    stoch = ta.stoch(df['High'], df['Low'], df['Close'])
    # STOCHk_14_3_3, STOCHd_14_3_3
    df['K'] = stoch['STOCHk_14_3_3']
    df['D'] = stoch['STOCHd_14_3_3']

    signals = []
    
    # Iterate through the DataFrame (starting from index 60 to have valid indicators)
    for i in range(60, len(df)):
        curr = df.iloc[i]
        prev = df.iloc[i-1]
        date_str = df.index[i].strftime('%Y-%m-%d')
        price = float(curr['Close'])
        
        # --- Strategy 1: Golden Cross (SMA 20 crosses above SMA 60) ---
        if prev['SMA_20'] <= prev['SMA_60'] and curr['SMA_20'] > curr['SMA_60']:
            signals.append({
                "date": date_str,
                "action": "BUY",
                "price": price,
                "reason": "Golden Cross: SMA 20 crossed above SMA 60. Trend reversal to bullish."
            })
            
        # --- Strategy 2: Dead Cross (SMA 20 crosses below SMA 60) ---
        elif prev['SMA_20'] >= prev['SMA_60'] and curr['SMA_20'] < curr['SMA_60']:
            signals.append({
                "date": date_str,
                "action": "SELL",
                "price": price,
                "reason": "Dead Cross: SMA 20 crossed below SMA 60. Trend reversal to bearish."
            })

        # --- Strategy 3: RSI Oversold + Reversal (RSI < 30 and curling up) ---
        if prev['RSI'] < 30 and curr['RSI'] > prev['RSI']:
             signals.append({
                "date": date_str,
                "action": "BUY",
                "price": price,
                "reason": f"RSI Oversold Reversal: RSI ({curr['RSI']:.1f}) dipped below 30 and is turning up."
            })

        # --- Strategy 4: Bollinger Band Squeeze (Price breaks upper band) ---
        if prev['Close'] < prev['BB_UPPER'] and curr['Close'] > curr['BB_UPPER']:
             signals.append({
                "date": date_str,
                "action": "BUY",
                "price": price,
                "reason": "Bollinger Breakout: Price broke above the upper Bollinger Band."
            })

    return signals
