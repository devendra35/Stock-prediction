import streamlit as st
import pandas as pd
import plotly.graph_objects as go


st.set_page_config(
    page_title="NEPSE Analyzer",
    layout="wide"
)


# Watermark
st.markdown(
    """
    <style>
    .watermark {
        position: fixed;
        bottom: 20px;
        right: 25px;
        opacity: 0.15;
        font-size: 25px;
        font-weight: bold;
        z-index: 999;
    }
    </style>

    <div class="watermark">
        DEVENDRA 
    </div>
    """,
    unsafe_allow_html=True
)


st.title(" NEPSE Stock Analyzer")

st.sidebar.header("Stock Selection")


symbol = st.sidebar.text_input(
    "Enter Stock Symbol",
    "NABIL"
)


file = f"data/{symbol}_AI_dataset.csv"


try:

    df = pd.read_csv(file)


    st.success(
        f"{symbol} loaded successfully "
    )


    # Price Chart

    st.subheader("Price History")


    fig = go.Figure()


    fig.add_trace(
        go.Scatter(
            x=df["date"],
            y=df["close"],
            name="Close Price"
        )
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )


    # Market Info Cards

    col1, col2, col3 = st.columns(3)


    col1.metric(
        "Current Price",
        df["close"].iloc[-1]
    )


    col2.metric(
        "Latest High",
        df["high"].iloc[-1]
    )


    col3.metric(
        "Volume",
        df["volume"].iloc[-1]
    )


    # Data Table

    st.subheader("Latest Market Data")


    st.dataframe(
        df.tail(20),
        use_container_width=True
    )


except FileNotFoundError:

    st.error(
        "Dataset not found. Run analyzer first."
    )