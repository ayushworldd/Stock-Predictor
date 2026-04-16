import numpy as np
from sklearn.preprocessing import PolynomialFeatures, MinMaxScaler
from sklearn.linear_model import LinearRegression

# ---------- POLYNOMIAL ---------- #
def train_model(data, degree=3):
    data['Days'] = np.arange(len(data))

    X = data[['Days']]
    y = data['Close']

    poly = PolynomialFeatures(degree=degree)
    X_poly = poly.fit_transform(X)

    model = LinearRegression()
    model.fit(X_poly, y)

    return model, poly

def predict_future(model, poly, data_len, days):
    future = np.array(range(data_len, data_len + days)).reshape(-1, 1)
    future_poly = poly.transform(future)
    return model.predict(future_poly)

# ---------- RSI ---------- #
def compute_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

# ---------- LSTM ---------- #
def train_lstm(data):
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import LSTM, Dense

    prices = data['Close'].values.reshape(-1, 1)

    if len(prices) < 60:
        raise ValueError("Not enough data")

    scaler = MinMaxScaler()
    scaled_data = scaler.fit_transform(prices)

    X, y = [], []
    for i in range(60, len(scaled_data)):
        X.append(scaled_data[i-60:i])
        y.append(scaled_data[i])

    X, y = np.array(X), np.array(y)

    model = Sequential()
    model.add(LSTM(64, return_sequences=True, input_shape=(X.shape[1], 1)))
    model.add(LSTM(64))
    model.add(Dense(1))

    model.compile(optimizer='adam', loss='mean_squared_error')
    model.fit(X, y, epochs=10, batch_size=32, verbose=0)

    return model, scaler

def predict_lstm(model, scaler, data, days):
    prices = data['Close'].values.reshape(-1, 1)
    scaled_data = scaler.transform(prices)

    last_60 = scaled_data[-60:]
    predictions = []

    current = last_60

    for _ in range(days):
        pred = model.predict(current.reshape(1, 60, 1), verbose=0)
        predictions.append(pred[0][0])
        current = np.append(current[1:], pred)

    predictions = scaler.inverse_transform(np.array(predictions).reshape(-1, 1))
    return predictions.flatten()