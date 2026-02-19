## Info about realistaion

- Data is being provided from binance public API, with no api key and so on.
- The pair, chosen to trade: ETHUSDT
- 1 day interval
- 500 last days
- size of trade: 10% of balance


## Strategy
Range breakout strategy. The simpliest possible strategy. Just buy, when price breaks above the 30 day period high and sell when price breaks below 30 day period low.

## Results

PnL: 162.32 </br>
Trades: 8 </br>
Drawdown max: -0.11% </br>

## When it works/fails

- Works when markets are trending with strong directional moves
- Fails in sideways markets with frequent false breakouts
- Fails when price oscillates around low-high boundaries
