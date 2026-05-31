from ta.momentum import RSIIndicator
from ta.trend import MACD

def add_indicators(data):

    rsi = RSIIndicator(close=data['Close'])

    data['RSI'] = rsi.rsi()

    macd = MACD(close=data['Close'])

    data['MACD'] = macd.macd()

    return data