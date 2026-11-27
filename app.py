import streamlit as st

st.set_page_config(
    page_title="配当金シミュレーター",
    page_icon="📈",
    layout="centered"
)

st.title("📈 配当金シミュレーター")

price = st.number_input(
    "株価（円）", min_value=1, value=2500
)

shares = st.number_input(
    "保有株数", min_value=1, value=100
)

dividend = st.number_input(
    "1株あたり年間配当金（円）",
    min_value=0.0, value=100.0
)

investment = price * shares
income = shares * dividend
yield_rate = dividend / price * 100

st.divider()

st.metric("投資金額", f"{investment:,.0f} 円")
st.metric("年間配当金", f"{income:,.0f} 円")
st.metric("配当利回り", f"{yield_rate:.2f} %")
st.metric("月平均配当金", f"{income / 12:,.0f} 円")
st.metric("10年間の配当金", f"{income * 10:,.0f} 円")

st.caption("税引前・株価と配当金が一定の場合")
