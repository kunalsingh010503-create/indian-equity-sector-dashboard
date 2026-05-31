import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO

from data_fetcher import get_historical_data_for_period, fetch_data, TICKERS
import metrics

st.set_page_config(page_title="Indian Equity Sector Rotation", layout="wide")

st.title("Indian Equity Sector Rotation Dashboard")
st.markdown("Analyze NIFTY Sector Indices to understand market cycles, relative strength, and momentum.")

st.sidebar.header("Dashboard Controls")

time_period_options = {
    "Trailing 1 Month": "1mo",
    "Trailing 3 Months": "3mo",
    "Trailing 6 Months": "6mo",
    "Trailing 1 Year": "1y",
    "Trailing 3 Years": "3y",
    "COVID Crash & Recovery (Jan 2020 - Dec 2021)": "covid",
    "RBI Rate Hiking Cycle (May 2022 - Mar 2024)": "rbi"
}

selected_period_label = st.sidebar.selectbox("Select Time Period", list(time_period_options.keys()), index=3)
selected_period_val = time_period_options[selected_period_label]

return_type = st.sidebar.radio("Return Type", ["Absolute Returns", "Relative Returns (vs NIFTY 50)"])

with st.spinner("Fetching data from Yahoo Finance..."):
    if selected_period_val == "covid":
        df = fetch_data(start_date="2020-01-01", end_date="2021-12-31")
    elif selected_period_val == "rbi":
        df = fetch_data(start_date="2022-05-01", end_date="2024-03-31")
    else:
        df = get_historical_data_for_period(period=selected_period_val)

if df.empty:
    st.error("No data found for the selected period.")
    st.stop()

st.markdown(f"### Performance Overview: {selected_period_label}")

if return_type == "Absolute Returns":
    perf_df = metrics.calculate_returns(df)
    y_label = "Cumulative Return (Base 100)"
else:
    perf_df = metrics.calculate_relative_strength(df)
    y_label = "Relative Return vs NIFTY 50 (Base 100)"

fig_perf = px.line(perf_df, x=perf_df.index, y=perf_df.columns, 
                   labels={"value": y_label, "Date": "Date", "variable": "Sector"},
                   title=f"{return_type} over {selected_period_label}")
fig_perf.update_layout(hovermode="x unified", legend_title_text='')
st.plotly_chart(fig_perf, use_container_width=True)


col1, col2 = st.columns(2)

with col1:
    st.subheader("Rolling 30-Day Momentum")
    mom_df = metrics.calculate_momentum(df, window=30)
    fig_mom = px.line(mom_df.dropna(how='all'), title="30-Day Rolling Returns (%)")
    fig_mom.update_layout(showlegend=False, hovermode="x unified")
    st.plotly_chart(fig_mom, use_container_width=True)

with col2:
    st.subheader("Maximum Drawdown Analysis")
    dd_df, max_dd = metrics.calculate_drawdowns(df)
    fig_dd = px.bar(max_dd, orientation='h', title="Maximum Drawdown (%)", 
                    labels={"value": "Drawdown (%)", "index": "Sector"})
    fig_dd.update_layout(showlegend=False)
    fig_dd.update_traces(marker_color='red')
    st.plotly_chart(fig_dd, use_container_width=True)

st.divider()

st.markdown("### Portfolio Construction: Correlation & Insights")
st.markdown("""
> **Analyst Insight:** *Look closely at the correlation between NIFTY IT and NIFTY Bank during rate-hiking cycles (2022-23). They often show negative or very low correlation, suggesting a natural hedge for portfolios overweight on financials.*
""")

corr_matrix = metrics.calculate_correlation(df)
fig_corr = px.imshow(corr_matrix, text_auto=".2f", aspect="auto", 
                     color_continuous_scale="RdBu_r", zmin=-1, zmax=1,
                     title="Daily Returns Correlation Matrix")
st.plotly_chart(fig_corr, use_container_width=True)


st.subheader("Performance Summary Table")
summary_df = metrics.get_performance_summary(df)
st.dataframe(summary_df.style.format("{:.2f}"))

# Excel Export Functionality
def to_excel(df, summary, corr):
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Raw Data')
        summary.to_excel(writer, sheet_name='Summary')
        corr.to_excel(writer, sheet_name='Correlation')
    processed_data = output.getvalue()
    return processed_data

excel_data = to_excel(df, summary_df, corr_matrix)

st.download_button(
    label="Export Data to Excel",
    data=excel_data,
    file_name=f"sector_rotation_{selected_period_val}.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)
