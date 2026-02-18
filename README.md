# GoldVision
Gold trading app with ML predictions, smart entry/exit, news sentiment, real-time MT5 data.

## Setup
1. Install requirements: `pip install -r requirements.txt`
2. Add .env file with MT5_LOGIN=your_login, MT5_PASSWORD=your_pass, MT5_SERVER=your_server (e.g., "MetaQuotes-Demo")
3. Run: `start.bat`
4. Open frontend/index.html in browser.

## Features
- Real-time gold prices via MT5.
- ML prediction (LSTM) for next price.
- Strategy: Buy/sell based on RSI/MACD + ML confidence > 70%.
- Risk: 1% per trade, trailing stop.
- UI: Gold theme dashboard.