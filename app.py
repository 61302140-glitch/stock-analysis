import streamlit as st
import yfinance as yf
import pandas as pd
from ta.momentum import RSIIndicator
from ta.trend import MACD

st.set_page_config(
    page_title="Stock Analysis",
    layout="wide"
)

st.title("Stock Analysis System")

ticker = st.text_input(
    "Ticker",
    "2330.TW"
)

if st.button("Analyze"):

    df = yf.download(
        ticker,
        start="2024-01-01",
        auto_adjust=True
    )

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    close = df["Close"]

    df["MA20"] = close.rolling(20).mean()
    df["MA60"] = close.rolling(60).mean()

    rsi = RSIIndicator(close=close)
    df["RSI"] = rsi.rsi()

    macd = MACD(close=close)

    df["MACD"] = macd.macd()
    df["MACD_SIGNAL"] = macd.macd_signal()

    st.subheader("Latest Data")
    st.dataframe(df.tail())

    st.subheader("Price and Moving Average")
    st.line_chart(df[["Close", "MA20", "MA60"]])

    st.subheader("RSI")
    st.line_chart(df["RSI"])

    st.subheader("MACD")
    st.line_chart(df[["MACD", "MACD_SIGNAL"]])