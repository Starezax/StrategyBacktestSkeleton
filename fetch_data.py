import requests
import pandas as pd

symbol = 'ETHUSDT'
interval = '1d'
limit = 500

url = f'https://api.binance.com/api/v3/klines?symbol={symbol}&interval={interval}&limit={limit}'
response = requests.get(url)
data = response.json()

df = pd.DataFrame(data)
df['timestamp'] = pd.to_datetime(df[0], unit='ms')
df['close'] = df[4].astype(float)
df[['timestamp', 'close']].to_csv('data.csv', index=False)
