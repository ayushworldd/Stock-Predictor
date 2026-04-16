import yfinance as yf

INDIAN_STOCKS = {
    "Reliance": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS",
    "SBI": "SBIN.NS",
    "Wipro": "WIPRO.NS",
    "HCL Tech": "HCLTECH.NS",
    "L&T": "LT.NS",
    "Axis Bank": "AXISBANK.NS",
    "Kotak Bank": "KOTAKBANK.NS",
    "ITC": "ITC.NS",
    "Adani Enterprises": "ADANIENT.NS",
    "Adani Ports": "ADANIPORTS.NS",
    "Bharti Airtel": "BHARTIARTL.NS",
    "Maruti Suzuki": "MARUTI.NS",
    "Tata Motors": "TATAMOTORS.NS",
    "Tata Steel": "TATASTEEL.NS",
    "Power Grid": "POWERGRID.NS",
    "NTPC": "NTPC.NS",
    "Mazagon Dock": "MAZDOCK.NS",
}

def get_stock_data(ticker, period="1mo", interval="1d"):
    data = yf.download(ticker, period=period, interval=interval)

    data.reset_index(inplace=True)

    if 'Datetime' not in data.columns:
        data.rename(columns={'Date': 'Datetime'}, inplace=True)

    data = data.sort_index()

    return data