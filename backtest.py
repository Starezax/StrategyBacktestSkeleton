import pandas as pd

df = pd.read_csv('data.csv')
df['price'] = df['close']

LOOKBACK_PERIOD = 30
TRADE_SIZE = 0.1
STARTING_BALANCE = 100000
curr_pos = 0
pnl = 0
curr_ballance = STARTING_BALANCE
num_trades = 0
balance_history = []
entry_price = 0

df['range_high'] = df['price'].rolling(LOOKBACK_PERIOD).max()
df['range_low'] = df['price'].rolling(LOOKBACK_PERIOD).min()

for i in range(LOOKBACK_PERIOD + 1, len(df)):
    current_price = df.iloc[i]['price']
    prev_price = df.iloc[i-1]['price']
    range_high = df.iloc[i-1]['range_high']
    range_low = df.iloc[i-1]['range_low']
    
    if curr_pos == 0 and current_price > range_high:
        curr_pos = TRADE_SIZE
        entry_price = current_price
        curr_ballance -= current_price * TRADE_SIZE
        num_trades += 1
    
    elif curr_pos > 0 and current_price < range_low:
        exit_value = current_price * curr_pos
        curr_ballance += exit_value
        curr_pos = 0
        num_trades += 1
    
    curr_state = curr_ballance + (curr_pos * current_price if curr_pos > 0 else 0)
    balance_history.append(curr_state)

if curr_pos > 0:
    curr_ballance += df.iloc[-1]['price'] * curr_pos
    curr_pos = 0

final_equity = curr_ballance
final_pnl = final_equity - STARTING_BALANCE

peak = balance_history[0]
max_drawdown = 0
for el in balance_history:
    if el > peak:
        peak = el
    dd = (el - peak) / peak
    if dd < max_drawdown:
        max_drawdown = dd
print(f'PnL: {final_pnl:.2f}')
print(f'Trades: {num_trades}')
print(f'Drawdown max: {max_drawdown*100:.2f}%')
