import pandas as pd
import numpy as np

def compute_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def generate_signals(data):
    data = data.copy()

    data['MA20'] = data['Close'].rolling(20).mean()
    data['MA50'] = data['Close'].rolling(50).mean()
    data['RSI'] = compute_rsi(data['Close'])

    buy = (data['MA20'] > data['MA50']) & (data['RSI'] < 70)
    sell = (data['MA20'] < data['MA50']) & (data['RSI'] > 30)

    data['Signal'] = np.where(buy, "BUY",
                        np.where(sell, "SELL", "HOLD"))

    data.dropna(inplace=True)
    return data

def backtest_strategy(data, initial_balance=100000):
    data = data.copy().reset_index(drop=True)  # ✅ FIX

    balance = initial_balance
    position = 0
    entry_price = 0

    trades = []

    for i in range(len(data)):
        signal = str(data.loc[i, 'Signal'])   # ✅ FIX (IMPORTANT)
        price = float(data.loc[i, 'Close'])   # ✅ FIX

        # BUY
        if signal == "BUY" and position == 0:
            position = int(balance // price)

            if position > 0:
                entry_price = price
                balance -= position * price

                trades.append({
                    "Type": "BUY",
                    "Price": price,
                    "Shares": position
                })

        # SELL
        elif signal == "SELL" and position > 0:
            balance += position * price
            profit = (price - entry_price) * position

            trades.append({
                "Type": "SELL",
                "Price": price,
                "Shares": position,
                "Profit": profit
            })

            position = 0

    final_value = balance + position * data.loc[len(data)-1, 'Close']
    total_profit = final_value - initial_balance
    return_pct = (total_profit / initial_balance) * 100

    return final_value, total_profit, return_pct, trades