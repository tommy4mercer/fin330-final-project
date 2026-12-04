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
ticker = st.text_input("Stock ticker", "AAPL").upper()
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

c1, c2, c3, c4 = st.columns(4)
c1.metric("Price", f"${price:.2f}")
c2.metric("Trend", trend)
c3.metric("RSI", f"{rsi_now:.1f}", rsi_signal)
c4.metric("Volatility", f"{vol:.1%}", risk)
st.line_chart(pd.DataFrame({"Close": close, "20-day MA": ma20, "50-day MA": ma50}))
st.line_chart(rsi.rename("RSI"))
st.subheader(f"Recommendation: {rec}")
st.write(f"The stock is in a {trend.lower()}, RSI is {rsi_signal.lower()}, and volatility risk is {risk.lower()}.")

# ---------------- PART 2: PORTFOLIO ----------------
st.header("Part 2: Portfolio Dashboard")
stocks = st.text_input("Five stocks (comma separated)", "AAPL, MSFT, JPM, JNJ, XOM").upper().replace(" ", "").split(",")
weights = [float(w) for w in st.text_input("Weights in % (comma separated)", "25, 20, 20, 20, 15").split(",")]
benchmark = st.text_input("Benchmark", "SPY").upper()
rf = 0.04  # risk-free rate

if len(stocks) != 5 or len(weights) != 5 or sum(weights) != 100:
    st.error("Enter 5 stocks and 5 weights that add up to 100.")
    st.stop()

prices = get_prices(stocks + [benchmark], "1y")
returns = prices.pct_change().dropna()
port = returns[stocks].dot(np.array(weights) / 100)  # portfolio daily returns
bench = returns[benchmark]                           # benchmark daily returns

port_total = (1 + port).prod() - 1
bench_total = (1 + bench).prod() - 1
port_vol = port.std() * np.sqrt(252)
bench_vol = bench.std() * np.sqrt(252)
port_sharpe = (port.mean() * 252 - rf) / port_vol
bench_sharpe = (bench.mean() * 252 - rf) / bench_vol

st.table(pd.DataFrame({
    "Portfolio": [f"{port_total:.2%}", f"{port_vol:.2%}", f"{port_sharpe:.2f}"],
    benchmark: [f"{bench_total:.2%}", f"{bench_vol:.2%}", f"{bench_sharpe:.2f}"],
}, index=["Total return", "Annualized volatility", "Sharpe ratio"]))
st.line_chart((1 + pd.DataFrame({"Portfolio": port, benchmark: bench})).cumprod())
st.write("Daily returns (last 5 days)")
st.dataframe(returns.tail())

result = "outperformed" if port_total > bench_total else "underperformed"
st.write(f"The portfolio {result} {benchmark} by {abs(port_total - bench_total):.2%}. "
         f"It was {'more' if port_vol > bench_vol else 'less'} risky, and its Sharpe ratio was "
         f"{'higher' if port_sharpe > bench_sharpe else 'lower'}, so it was "
         f"{'more' if port_sharpe > bench_sharpe else 'less'} efficient than the market.")
