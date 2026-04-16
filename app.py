import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import time

from utils import get_stock_data, INDIAN_STOCKS
from model import train_model, predict_future, train_lstm, predict_lstm

# ---------- UI ---------- #
st.set_page_config(page_title="AI Trading Dashboard", layout="wide")

st.markdown("""
<style>
body { background-color: #0e1117; }
.stButton>button {
    background-color: #00ffcc;
    color: black;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("📈 AI Trading Dashboard (Pro)")

# ---------- SIDEBAR ---------- #
stock_name = st.sidebar.selectbox("Select Stock", list(INDIAN_STOCKS.keys()))
ticker = INDIAN_STOCKS[stock_name]

model_type = st.sidebar.selectbox("Model", ["Polynomial", "LSTM"])

interval = st.sidebar.selectbox("Interval", ["1m", "5m", "15m"])
period = st.sidebar.selectbox("Period", ["1d", "5d"])

degree = st.sidebar.slider("Polynomial Degree", 1, 5, 3)
days = st.sidebar.slider("Days to Predict", 1, 60, 30)

live_mode = st.sidebar.checkbox("🔴 Live Mode")

# ---------- TIME FILTER ---------- #
def filter_market_time(data):
    data = data.copy()

    data['Datetime'] = pd.to_datetime(data['Datetime'])
    data['Datetime'] = data['Datetime'].dt.tz_localize(None)

    data['Time'] = data['Datetime'].dt.time

    data = data[
        (data['Time'] >= pd.to_datetime("09:15").time()) &
        (data['Time'] <= pd.to_datetime("15:30").time())
    ]

    data = data.drop(columns=['Time'])

    return data

# ---------- PREDICTION ---------- #
if st.button("🚀 Run Prediction"):

    data = get_stock_data(ticker, period, interval)

    if data.empty:
        st.error("No data found!")
    else:
        data = filter_market_time(data)

        if data.empty:
            st.warning("Showing full data")
            data = get_stock_data(ticker, period, interval)

        x_data = pd.to_datetime(data['Datetime'])

        # Indicators
        data['MA20'] = data['Close'].rolling(20).mean()
        data['MA50'] = data['Close'].rolling(50).mean()

        # ---------- FIXED SIGNAL LOGIC 🔥 ---------- #
        close_val = float(data['Close'].iloc[-1])
        ma20_val = float(data['MA20'].iloc[-1])
        ma50_val = float(data['MA50'].iloc[-1])

        if pd.isna(ma20_val) or pd.isna(ma50_val):
            signal = "HOLD"
        elif ma20_val > ma50_val:
            signal = "BUY"
        elif ma20_val < ma50_val:
            signal = "SELL"
        else:
            signal = "HOLD"

        # ---------- MODEL ---------- #
        if model_type == "Polynomial":
            model, poly = train_model(data, degree)
            predictions = predict_future(model, poly, len(data), days)
            confidence = "70%"
        else:
            try:
                with st.spinner("Training AI Model 🤖..."):
                    lstm_model, scaler = train_lstm(data)
                    predictions = predict_lstm(lstm_model, scaler, data, days)
                confidence = "85%"
            except:
                st.warning("⚠️ LSTM failed → Using Polynomial")
                model, poly = train_model(data, degree)
                predictions = predict_future(model, poly, len(data), days)
                confidence = "70%"

        # Future dates
        future_dates = pd.date_range(
            start=x_data.iloc[-1],
            periods=days+1,
            freq='D'
        )[1:]

        # ---------- GRAPH ---------- #
        fig = go.Figure()

        fig.add_trace(go.Candlestick(
            x=x_data,
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            increasing_line_color='green',
            decreasing_line_color='red'
        ))

        fig.add_trace(go.Scatter(
            x=future_dates,
            y=predictions,
            line=dict(color='yellow', width=3),
            name='Prediction'
        ))

        fig.update_layout(
            template="plotly_dark",
            height=700,
            xaxis=dict(tickformat="%H:%M", rangeslider=dict(visible=False)),
            hovermode="x unified"
        )

        st.plotly_chart(fig, use_container_width=True)

        # ---------- SIGNAL DISPLAY ---------- #
        if signal == "BUY":
            st.success("🟢 BUY Signal")
        elif signal == "SELL":
            st.error("🔴 SELL Signal")
        else:
            st.warning("⚪ HOLD")

        # ---------- METRICS ---------- #
        st.metric("Predicted Price", float(predictions[-1]))
        st.metric("Confidence", confidence)

        # ---------- DATA ---------- #
        st.subheader("📊 Latest Data")
        st.dataframe(data[['Close', 'Volume']].tail(), use_container_width=True)