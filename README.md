# FIN 330 Final Project: Stock Trend Analysis & Portfolio Dashboard

- **Live app:** https://fin330-stock-dashboard.streamlit.app
- **Repository:** https://github.com/tommy4mercer/fin330-final-project

A Streamlit app with two sections:

- **Part 1: Individual Stock Analysis.** 6 months of daily prices for one stock (default: Coca-Cola, KO). Shows the 20- and 50-day moving averages and trend, the 14-day RSI, 20-day annualized volatility, and a Buy / Sell / Hold recommendation.
- **Part 2: Portfolio Dashboard.** A five-stock, equal-weighted (20% each) consumer staples and retail portfolio: Coca-Cola (KO), PepsiCo (PEP), Walmart (WMT), Costco (COST) and Target (TGT), compared with SPY. Uses 1 year of prices and shows daily and total returns for each stock, the portfolio and the benchmark, plus relative performance, annualized volatility, Sharpe ratio and an interpretation.

Every ticker and weight can be changed in the app. Data comes from Yahoo Finance via `yfinance`. No API key or secrets are needed.

## Files
| File | Purpose |
|---|---|
| `app.py` | The Streamlit app |
| `FIN330_Final_Project.ipynb` | Google Colab notebook with the same calculations, charts and written interpretation |
| `requirements.txt` | Python packages Streamlit Cloud installs |

## Run the notebook in Google Colab
Open https://colab.research.google.com, choose **File → Upload notebook**, pick `FIN330_Final_Project.ipynb`, then click **Runtime → Run all**.

## Run the app locally
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Methods
- **Trend:** Strong Uptrend if Price > 20MA > 50MA; Strong Downtrend if Price < 20MA < 50MA; otherwise Mixed.
- **RSI (14-day, simple averages of gains and losses):** Overbought > 70, Oversold < 30, otherwise Neutral.
- **Volatility:** standard deviation of the last 20 daily returns × √252. High > 40%, Medium > 25%, otherwise Low.
- **Recommendation:** Buy = strong uptrend and not overbought; Sell = strong downtrend and not oversold; otherwise Hold.
- **Portfolio daily return** = weighted sum of the stocks' daily returns. **Total return** = product of (1 + daily return) − 1.
- **Sharpe ratio** = (mean daily return × 252 − 4% risk-free rate) / annualized volatility.

For educational purposes only; not investment advice.
