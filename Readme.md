# 📈 AI Stock Trading Dashboard (Pro)

An advanced **AI-based Stock Price Prediction & Trading Dashboard** built using **Python, Streamlit, Machine Learning, and Deep Learning (LSTM)**.
This project provides **real-time stock analysis, price prediction, and trading signals** for Indian stock market.

---

## 🚀 Features

* 📊 Real-time stock data using **Yahoo Finance (yfinance)**
* 📈 Interactive **Candlestick Charts (Plotly)**
* 🤖 Machine Learning Models:

  * Polynomial Regression
  * LSTM (Deep Learning)
* 📉 Future Price Prediction (up to 60 days)
* 🟢 Trading Signals (BUY / SELL / HOLD)
* 🔴 Live Market Mode (auto refresh)
* 📊 Technical Indicators:

  * Moving Average (MA20, MA50)
* 📋 Latest Data Table
* ⚡ Fast and Responsive UI (Streamlit)

---

## 🧠 Tech Stack

* **Frontend/UI**: Streamlit
* **Backend Logic**: Python
* **Data Source**: yfinance API
* **Visualization**: Plotly
* **Machine Learning**: scikit-learn
* **Deep Learning**: TensorFlow (LSTM)

---

## 📁 Project Structure

```
stock-prediction-app/
│
├── app.py          # Main Streamlit UI
├── model.py        # ML & LSTM models
├── utils.py        # Data fetching (yfinance)
├── trading_bot.py  # Trading logic (signals)
├── auth.py         # Authentication (optional)
└── requirements.txt
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/stock-prediction-app.git
cd stock-prediction-app
```

---

### 2️⃣ Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run Application

```bash
streamlit run app.py
```

---

## 🌐 Output

Open in browser:

```
http://localhost:8501
```

---

## 📊 How It Works

1. User selects stock, interval, and model
2. Data is fetched using **yfinance API**
3. Data is processed and indicators are calculated
4. Selected model (Polynomial / LSTM) is trained
5. Future stock prices are predicted
6. Trading signals are generated
7. Results displayed via interactive charts

---

## 📉 Trading Strategy

* **BUY** → MA20 > MA50
* **SELL** → MA20 < MA50
* **HOLD** → No clear trend

---

## ⚠️ Limitations

* Predictions are not 100% accurate
* Does not consider news or sentiment analysis
* Depends on historical data

---

## 🚀 Future Improvements

* Add RSI & MACD indicators
* Integrate live trading APIs (Zerodha, Upstox)
* Add portfolio management
* Deploy as web/mobile app
* AI-based sentiment analysis

---

## 🎯 Use Cases

* Stock market learning
* Trading decision support
* Data visualization
* ML/DL project demonstration

---

## 👨‍💻 Author

**Ayush Choudhary**

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!

---

## 📌 Disclaimer

This project is for **educational purposes only**.
Stock market investments involve risk. Use at your own discretion.

---
