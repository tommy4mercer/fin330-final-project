# FIN 330 Final Project - Stock Analysis and Portfolio Dashboard
# Run with:  streamlit run app.py
import numpy as np
import pandas as pd
import streamlit as st
import yfinance as yf

st.title("Stock Analysis & Portfolio Dashboard")


@st.cache_data(ttl=3600)
def get_prices(tickers, period):
    # Download daily closing prices (one column per ticker)
    return yf.download(tickers, period=period, auto_adjust=True, progress=False)["Close"].dropna()


# ---------------- PART 1: INDIVIDUAL STOCK ----------------
st.header("Part 1: Individual Stock Analysis")
ticker = st.text_input("Stock ticker", "KO").upper()
close = get_prices([ticker], "6mo")[ticker]

# Moving averages and trend
ma20 = close.rolling(20).mean()
ma50 = close.rolling(50).mean()
price = close.iloc[-1]
if price > ma20.iloc[-1] > ma50.iloc[-1]:
    trend = "Strong Uptrend"
elif price < ma20.iloc[-1] < ma50.iloc[-1]:
    trend = "Strong Downtrend"
else:
    trend = "Mixed Trend"

# 14-day RSI
change = close.diff()
avg_gain = change.clip(lower=0).rolling(14).mean()
avg_loss = -change.clip(upper=0).rolling(14).mean()
rsi = 100 - 100 / (1 + avg_gain / avg_loss)
rsi_now = rsi.iloc[-1]
rsi_signal = "Overbought" if rsi_now > 70 else "Oversold" if rsi_now < 30 else "Neutral"

# 20-day annualized volatility
vol = close.pct_change().tail(20).std() * np.sqrt(252)
risk = "High" if vol > 0.40 else "Medium" if vol > 0.25 else "Low"

# Recommendation
if trend == "Strong Uptrend" and rsi_signal != "Overbought":
    rec = "Buy"
elif trend == "Strong Downtrend" and rsi_signal != "Oversold":
    rec = "Sell"
else:
    rec = "Hold"

c1, c2, c3 = st.columns(3)
c1.metric("Price", f"${price:.2f}")
c2.metric("20-day MA", f"${ma20.iloc[-1]:.2f}")
c3.metric("50-day MA", f"${ma50.iloc[-1]:.2f}")
c4, c5, c6 = st.columns(3)
c4.metric("Trend", trend)
c5.metric("RSI (14-day)", f"{rsi_now:.1f}", rsi_signal, delta_color="off")
c6.metric("Volatility (20-day)", f"{vol:.1%}", f"{risk} risk", delta_color="off")
st.line_chart(pd.DataFrame({"Close": close, "20-day MA": ma20, "50-day MA": ma50}))
st.line_chart(rsi.rename("RSI"))
st.subheader(f"Recommendation: {rec}")
st.write(f"The stock is in a {trend.lower()}, RSI is {rsi_signal.lower()}, and volatility risk is {risk.lower()}.")

# ---------------- PART 2: PORTFOLIO ----------------
st.header("Part 2: Portfolio Dashboard")
stocks = st.text_input("Five stocks (comma separated)", "KO, PEP, WMT, COST, TGT").upper().replace(" ", "").split(",")
weights = [float(w) for w in st.text_input("Weights in % (comma separated)", "20, 20, 20, 20, 20").split(",")]
benchmark = st.text_input("Benchmark", "SPY").upper()
rf = 0.04  # risk-free rate

if len(stocks) != 5 or len(weights) != 5 or sum(weights) != 100:
    st.error("Enter 5 stocks and 5 weights that add up to 100.")
    st.stop()


def stats(r):
    # Total return, annualized volatility and Sharpe ratio for one series of daily returns
    vol = r.std() * np.sqrt(252)
    return pd.Series({"Total return": (1 + r).prod() - 1, "Volatility": vol,
                      "Sharpe ratio": (r.mean() * 252 - rf) / vol})


prices = get_prices(stocks + [benchmark], "1y")[stocks + [benchmark]]
returns = prices.pct_change().dropna()                                # daily returns: each stock and benchmark
returns["Portfolio"] = returns[stocks].dot(np.array(weights) / 100)  # portfolio daily returns
results = returns.apply(stats).T                                      # one row per stock, benchmark, portfolio
p, b = results.loc["Portfolio"], results.loc[benchmark]

c1, c2, c3 = st.columns(3)
c1.metric("Portfolio return", f"{p['Total return']:.2%}")
c2.metric(f"{benchmark} return", f"{b['Total return']:.2%}")
c3.metric("Relative performance", f"{p['Total return'] - b['Total return']:+.2%}")
st.dataframe(results.style.format({"Total return": "{:.2%}", "Volatility": "{:.2%}", "Sharpe ratio": "{:.2f}"}))
st.line_chart((1 + returns[["Portfolio", benchmark]]).cumprod())
st.write("Daily returns (last 5 days)")
st.dataframe(returns.tail().style.format("{:.2%}"))

result = "outperformed" if p["Total return"] > b["Total return"] else "underperformed"
st.write(f"The portfolio {result} {benchmark} by {abs(p['Total return'] - b['Total return']):.2%}. "
         f"It was {'more' if p['Volatility'] > b['Volatility'] else 'less'} risky, and its Sharpe ratio was "
         f"{'higher' if p['Sharpe ratio'] > b['Sharpe ratio'] else 'lower'}, so it was "
         f"{'more' if p['Sharpe ratio'] > b['Sharpe ratio'] else 'less'} efficient than the market.")
