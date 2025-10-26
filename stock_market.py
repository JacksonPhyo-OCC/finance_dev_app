# stock_market.py
import streamlit as st
from datetime import date
import yfinance as yf
from prophet import Prophet
from prophet.plot import plot_plotly
import pandas as pd


def show_stock_market():
    st.title("📈 Simple Stock Forecast App")

    # Stock selection
    stocks = ["GOOG", "AAPL", "MSFT", "GME"]
    stock = st.selectbox("Choose a stock", stocks)
    years = st.slider("Years to predict:", 1, 4)

    # Download data
    data = yf.download(stock, "2015-01-01", date.today().strftime("%Y-%m-%d"))
    if data.empty:
        st.error("No data found")
        return

    df = data.reset_index()[["Date", "Close"]]
    df.columns = ["ds", "y"]
    df["y"] = pd.to_numeric(df["y"].values, errors="coerce")
    df = df.dropna()

    # Prophet
    model = Prophet()
    model.fit(df)
    future = model.make_future_dataframe(periods=years*365)
    forecast = model.predict(future)

    st.subheader("Forecast")
    st.write(forecast.tail())
    st.plotly_chart(plot_plotly(model, forecast))
