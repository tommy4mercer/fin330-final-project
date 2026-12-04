# Stock Trend Analysis & Portfolio Performance Dashboard

FIN 330 Final Project. A Streamlit app with two sections:

- **Part 1: Individual Stock Analysis.** 6 months of daily prices, 20/50-day moving averages and trend, 14-day RSI, 20-day annualized volatility, and a Buy / Sell / Hold recommendation with reasons.
- **Part 2: Portfolio Dashboard.** Five stocks with weights totaling 100% vs a benchmark ETF (default SPY), 1 year of prices, daily and total returns, relative performance, annualized volatility, Sharpe ratio, and a written interpretation.

Data comes from Yahoo Finance via `yfinance`. No API key or secrets are needed.

## Files
| File | Purpose |
|---|---|
| `app.py` | The Streamlit app |
| `FIN330_Final_Project.ipynb` | Google Colab notebook with the same calculations, charts and written interpretation |
| `requirements.txt` | Python packages Streamlit Cloud installs |

## Run on Streamlit Community Cloud
1. Upload `app.py`, `requirements.txt`, `.gitignore` and this README to a GitHub repository.
2. Go to https://share.streamlit.io, sign in with GitHub, click **Create app**, pick the repository, branch `main`, main file `app.py`.
3. Under **Advanced settings** choose Python 3.12. Click **Deploy**.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1    macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Methods
- Trend: Strong Uptrend if Price > 20MA > 50MA; Strong Downtrend if Price < 20MA < 50MA; otherwise Mixed.
- RSI (14-day, simple averages of gains and losses): Overbought > 70, Oversold < 30, otherwise Neutral.
- Volatility: standard deviation of the last 20 daily returns × √252. High > 40%, Medium > 25%, otherwise Low.
- Recommendation: Buy = strong uptrend and not overbought; Sell = strong downtrend and not oversold; otherwise Hold.
- Portfolio daily return = weighted sum of stock daily returns. Total return = product of (1 + daily return) − 1.
- Sharpe ratio = (mean daily return × 252 − risk-free rate) / annualized volatility.

For educational purposes only; not investment advice.
