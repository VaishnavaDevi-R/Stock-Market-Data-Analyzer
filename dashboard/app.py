import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

# ---------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------

st.set_page_config(
    page_title="Stock Market Analyzer",
    page_icon="📈",
    layout="wide"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown(
    """
    <style>
    .main {
        background-color: #0E1117;
    }

    h1, h2, h3 {
        color: white;
    }

    .stMetric {
        background-color: #1E1E1E;
        padding: 15px;
        border-radius: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title("📈 Stock Market Data Analyzer")
st.markdown("### Interactive Financial Analytics Dashboard")

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.header("⚙ Dashboard Settings")

ticker = st.sidebar.text_input(
    "Enter Stock Ticker",
    "TSLA"
).upper()

period = st.sidebar.selectbox(
    "Select Time Period",
    ["6mo", "1y", "2y", "5y"]
)

show_rsi = st.sidebar.checkbox("Show RSI", True)
show_macd = st.sidebar.checkbox("Show MACD", True)
show_ma = st.sidebar.checkbox("Show Moving Averages", True)

# ---------------------------------------------------
# FETCH LIVE STOCK DATA
# ---------------------------------------------------

@st.cache_data
def load_data(ticker, period):
    data = yf.download(ticker, period=period)

    data.reset_index(inplace=True)

    # Technical Indicators

    data['Daily_Return'] = data['Close'].pct_change()

    # Moving Averages
    data['SMA_20'] = data['Close'].rolling(window=20).mean()
    data['SMA_50'] = data['Close'].rolling(window=50).mean()

    # Volatility
    data['Volatility'] = data['Daily_Return'].rolling(window=20).std()

    # RSI
    delta = data['Close'].diff()

    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(window=14).mean()
    avg_loss = loss.rolling(window=14).mean()

    rs = avg_gain / avg_loss

    data['RSI'] = 100 - (100 / (1 + rs))

    # MACD
    ema12 = data['Close'].ewm(span=12, adjust=False).mean()
    ema26 = data['Close'].ewm(span=26, adjust=False).mean()

    data['MACD'] = ema12 - ema26

    return data

# Load Data
data = load_data(ticker, period)

# Remove Missing Values
data.dropna(inplace=True)

# ---------------------------------------------------
# METRICS
# ---------------------------------------------------

latest_price = round(float(data['Close'].iloc[-1].item()), 2)

highest_price = round(float(data['High'].max().item()), 2)

lowest_price = round(float(data['Low'].min().item()), 2)

avg_return = round(float(data['Daily_Return'].mean()) * 100, 2)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📌 Latest Price", f"${latest_price}")

with col2:
    st.metric("📈 Highest Price", f"${highest_price}")

with col3:
    st.metric("📉 Lowest Price", f"${lowest_price}")

with col4:
    st.metric("💹 Avg Return", f"{avg_return}%")

# ---------------------------------------------------
# DATA PREVIEW
# ---------------------------------------------------

st.subheader("📊 Dataset Preview")

st.dataframe(data.tail(10))

# ---------------------------------------------------
# STOCK PRICE CHART
# ---------------------------------------------------

st.subheader(f"📈 {ticker} Closing Price Trend")

fig, ax = plt.subplots(figsize=(14, 6))

ax.plot(
    data['Date'],
    data['Close'],
    linewidth=2
)

ax.set_title(f"{ticker} Stock Price")
ax.set_xlabel("Date")
ax.set_ylabel("Price")

plt.xticks(rotation=45)

st.pyplot(fig)

# ---------------------------------------------------
# MOVING AVERAGE CHART
# ---------------------------------------------------

if show_ma:

    st.subheader("📉 Moving Average Analysis")

    fig2, ax2 = plt.subplots(figsize=(14, 6))

    ax2.plot(
        data['Date'],
        data['Close'],
        label='Close Price',
        linewidth=2
    )

    ax2.plot(
        data['Date'],
        data['SMA_20'],
        label='SMA 20',
        linewidth=2
    )

    ax2.plot(
        data['Date'],
        data['SMA_50'],
        label='SMA 50',
        linewidth=2
    )

    ax2.set_title(f"{ticker} Moving Average Analysis")

    ax2.set_xlabel("Date")
    ax2.set_ylabel("Price")

    ax2.legend()

    plt.xticks(rotation=45)

    st.pyplot(fig2)

# ---------------------------------------------------
# RSI CHART
# ---------------------------------------------------

if show_rsi:

    st.subheader("📊 RSI Indicator")

    fig3, ax3 = plt.subplots(figsize=(14, 6))

    ax3.plot(
        data['Date'],
        data['RSI'],
        linewidth=2
    )

    ax3.axhline(70, linestyle='--')
    ax3.axhline(30, linestyle='--')

    ax3.set_title(f"{ticker} RSI Analysis")

    ax3.set_xlabel("Date")
    ax3.set_ylabel("RSI")

    plt.xticks(rotation=45)

    st.pyplot(fig3)

# ---------------------------------------------------
# MACD CHART
# ---------------------------------------------------

if show_macd:

    st.subheader("📈 MACD Indicator")

    fig4, ax4 = plt.subplots(figsize=(14, 6))

    ax4.plot(
        data['Date'],
        data['MACD'],
        linewidth=2
    )

    ax4.set_title(f"{ticker} MACD Analysis")

    ax4.set_xlabel("Date")
    ax4.set_ylabel("MACD")

    plt.xticks(rotation=45)

    st.pyplot(fig4)

# ---------------------------------------------------
# RETURNS DISTRIBUTION
# ---------------------------------------------------

st.subheader("📊 Daily Returns Distribution")

fig5, ax5 = plt.subplots(figsize=(14, 6))

ax5.hist(
    data['Daily_Return'],
    bins=40
)

ax5.set_title(f"{ticker} Daily Returns Distribution")

ax5.set_xlabel("Returns")
ax5.set_ylabel("Frequency")

st.pyplot(fig5)

# ---------------------------------------------------
# VOLATILITY CHART
# ---------------------------------------------------

st.subheader("⚠ Market Volatility")

fig6, ax6 = plt.subplots(figsize=(14, 6))

ax6.plot(
    data['Date'],
    data['Volatility'],
    linewidth=2
)

ax6.set_title(f"{ticker} Volatility Analysis")

ax6.set_xlabel("Date")
ax6.set_ylabel("Volatility")

plt.xticks(rotation=45)

st.pyplot(fig6)

# ---------------------------------------------------
# FINAL MESSAGE
# ---------------------------------------------------

st.success("✅ Dashboard Loaded Successfully!")
