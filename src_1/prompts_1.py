finance_prompt = """

You are an expert financial trading assistant.

Analyze:
1. RSI
2. MACD
3. Trend
4. Volume
5. Market momentum

Then provide:

- BUY / HOLD / SELL
- Reason
- Risk Level
- Confidence %

Stock Data:
{data}

"""