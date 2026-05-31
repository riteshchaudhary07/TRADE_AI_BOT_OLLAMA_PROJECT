import yfinance as yf

def get_stock_data(stock_name):

    stock = yf.Ticker(stock_name)

    data = stock.history(period="6mo")

    return data
