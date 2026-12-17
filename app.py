# Summit & Stream Outfitters - Sales Dashboard
# ITS 46600 Final Project - Muhammad Saif Ullah
# Run with: streamlit run app.py
# Based on the course starter kit and Dashboard Project Instructions (S1-S11).

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Summit & Stream Dashboard", layout="wide")
st.title("Summit & Stream Outfitters - Sales Dashboard")
st.caption("Sales filters update the KPIs, sales charts and table. Customers use Region and Segment only.")


# ---------- 1. Load data (cached so the Excel file is read only once) ----------
@st.cache_data
def load_data():
    file = Path(__file__).parent / "data" / "DataViz_Midterm_Synthetic_Dataset.xlsx"
    tx = pd.read_excel(file, sheet_name="Transactions")
    customers = pd.read_excel(file, sheet_name="Customers")
    states = pd.read_excel(file, sheet_name="State_Data")
    events = pd.read_excel(file, sheet_name="Events")
    return tx, customers, states, events


tx, customers, states, events = load_data()

# One colour per category, used in every chart (Okabe-Ito, colour-blind safe)
CATEGORY_COLORS = {
    "Apparel": "#0072B2",
    "Footwear": "#E69F00",
    "Equipment": "#009E73",
    "Accessories": "#CC79A7",
    "Nutrition": "#56B4E9",
}
SEGMENT_COLORS = {"Casual": "#999999", "Enthusiast": "#D55E00", "Pro": "#000000"}
GREY = "#4D4D4D"


def clean(fig, title):
    # same simple look for every chart
    fig.update_layout(title=title, template="simple_white", height=400, legend_title="")
    return fig


# ---------- 2. Slicers in the sidebar ----------
st.sidebar.header("Filters")

year_list = sorted(tx["Year"].unique())
region_list = sorted(tx["Region"].unique())
category_list = sorted(tx["Category"].unique())
channel_list = sorted(tx["Channel"].unique())
segment_list = sorted(customers["Segment"].unique())

years = st.sidebar.multiselect("Year", year_list, default=year_list, key="year")
regions = st.sidebar.multiselect("Region", region_list, default=region_list, key="region")
categories = st.sidebar.multiselect("Category", category_list, default=category_list, key="category")
channels = st.sidebar.multiselect("Channel", channel_list, default=channel_list, key="channel")
segments = st.sidebar.multiselect("Customer segment (Customers tab)", segment_list,
                                  default=segment_list, key="segment")


def reset_filters():
    st.session_state["year"] = year_list
    st.session_state["region"] = region_list
    st.session_state["category"] = category_list
    st.session_state["channel"] = channel_list
    st.session_state["segment"] = segment_list


st.sidebar.button("Reset filters", on_click=reset_filters)

# ---------- 3. Filter the Transactions sheet ----------
df = tx[
    tx["Year"].isin(years)
    & tx["Region"].isin(regions)
    & tx["Category"].isin(categories)
    & tx["Channel"].isin(channels)
]

if df.empty:
    st.warning("No data matches these filters. Select more options or click Reset filters.")


def format_money(amount):
    if abs(amount) >= 1_000_000:
        return f"${amount / 1_000_000:.2f}M"
    return f"${amount:,.0f}"


# ---------- 4. KPI cards ----------
if not df.empty:
    revenue = df["Revenue"].sum()
    profit = df["Profit"].sum()
    margin = profit / revenue if revenue else 0
    orders = len(df)
    return_rate = (df["Returned"] == "Yes").mean()

    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Revenue", format_money(revenue))
    k2.metric("Profit", format_money(profit))
    k3.metric("Profit margin", f"{margin:.1%}")
    k4.metric("Orders", f"{orders:,}")
    k5.metric("Return rate", f"{return_rate:.1%}")

    # ---------- 5. Charts ----------
    # Weekly revenue line, with promotion and outage periods shaded
    weekly = df.resample("W", on="Date")["Revenue"].sum().reset_index()
    # Leave gaps for weeks outside the selected years.
    week_start = weekly["Date"] - pd.Timedelta(days=6)
    selected_weeks = weekly["Date"].dt.year.isin(years) | week_start.dt.year.isin(years)
    weekly.loc[~selected_weeks, "Revenue"] = float("nan")
    fig_trend = px.line(weekly, x="Date", y="Revenue", color_discrete_sequence=[GREY])
    fig_trend.update_traces(connectgaps=False)
    for _, e in events[events["Start"].dt.year.isin(years)].iterrows():
        if e["Type"] == "Disruption":
            fig_trend.add_vrect(x0=e["Start"], x1=e["End"] + pd.Timedelta(days=1), fillcolor="#D55E00", opacity=0.3, line_width=0)
        else:
            fig_trend.add_vrect(x0=e["Start"], x1=e["End"] + pd.Timedelta(days=1), fillcolor="grey", opacity=0.2, line_width=0)
    fig_trend.update_xaxes(title="Week ending")
    fig_trend.update_yaxes(title="Weekly revenue ($)", tickformat="$,.0f")
    clean(fig_trend, "Weekly revenue")

    # Quarterly revenue by category, stacked
    df_q = df.copy()
    df_q["Quarter_Label"] = df_q["Year"].astype(str) + "-" + df_q["Quarter"]
    by_quarter = df_q.groupby(["Quarter_Label", "Category"], as_index=False)["Revenue"].sum()
    fig_mix = px.bar(by_quarter, x="Quarter_Label", y="Revenue", color="Category",
                     color_discrete_map=CATEGORY_COLORS, barmode="stack",
                     category_orders={"Category": list(CATEGORY_COLORS),
                                      "Quarter_Label": sorted(by_quarter["Quarter_Label"].unique())})
    fig_mix.update_xaxes(title="Quarter")
    fig_mix.update_yaxes(title="Revenue ($)", tickformat="$,.0f")
    clean(fig_mix, "Quarterly revenue by category")

    # Profit margin by subcategory, sorted, with the overall margin as a dashed line
    by_sub = df.groupby("Subcategory", as_index=False)[["Revenue", "Profit"]].sum()
    by_sub["Margin"] = by_sub["Profit"] / by_sub["Revenue"].replace(0, float("nan"))
    by_sub = by_sub.dropna(subset=["Margin"])
    by_sub = by_sub.sort_values("Margin")
    fig_bar = px.bar(by_sub, x="Margin", y="Subcategory", orientation="h",
                     color_discrete_sequence=[GREY], text_auto=".0%")
    fig_bar.update_traces(textposition="outside", cliponaxis=False)
    fig_bar.add_vline(x=margin, line_dash="dash", line_color="#D55E00", line_width=2,
                      opacity=1, layer="above",
                      annotation_text=f"Overall {margin:.0%}", annotation_position="top")
    fig_bar.update_xaxes(title="Profit margin (%)", tickformat=".0%", rangemode="tozero")
    if not by_sub.empty:
        low = min(0, by_sub["Margin"].min(), margin)
        high = max(0, by_sub["Margin"].max(), margin)
        fig_bar.update_xaxes(range=[low - 0.08 if low < 0 else 0, high + 0.08])
    fig_bar.update_yaxes(title="")
    clean(fig_bar, "Profit margin by subcategory")

    # Revenue per 1,000 residents by state (a rate, not a total)
    by_state = df.groupby("State", as_index=False)["Revenue"].sum()
    by_state = by_state.merge(states[["Abbrev", "State", "Population_2023_M"]],
                              left_on="State", right_on="Abbrev")
    by_state["Per_1000"] = by_state["Revenue"] / (by_state["Population_2023_M"] * 1000)
    fig_map = px.choropleth(by_state, locations="Abbrev", locationmode="USA-states",
                            scope="usa", color="Per_1000", color_continuous_scale="Blues",
                            hover_name="State_y", labels={"Per_1000": "$ per 1,000 residents"})
    clean(fig_map, "Revenue per 1,000 residents by state")

# Customers: income vs total spend (uses the Customers sheet, not df)
cust = customers[customers["Region"].isin(regions) & customers["Segment"].isin(segments)]
if not cust.empty:
    fig_scatter = px.scatter(cust, x="Annual_Income_K", y="Total_Spend", color="Segment",
                             color_discrete_map=SEGMENT_COLORS, opacity=0.6,
                             category_orders={"Segment": ["Casual", "Enthusiast", "Pro"]},
                             log_x=True, log_y=True)
    fig_scatter.update_xaxes(title="Annual income ($ thousands, log scale)")
    fig_scatter.update_yaxes(title="Total spend ($, log scale)")
    clean(fig_scatter, "Customer income vs. total spend by segment")

# ---------- 6. Layout ----------
tab1, tab2, tab3 = st.tabs(["Overview", "Customers", "Data table"])

with tab1:
    if not df.empty:
        left, right = st.columns([3, 2])
        left.plotly_chart(fig_trend)
        left.caption("Grey = promotions; orange = outage. Event dates follow Year only.")
        right.plotly_chart(fig_map)
        right.caption("Rates use 2023 state population for every selection.")
        left2, right2 = st.columns(2)
        left2.plotly_chart(fig_mix)
        right2.plotly_chart(fig_bar)

with tab2:
    st.info("This chart only responds to Region and Customer segment. The Customers sheet "
            "has no Year, Category or Channel column, so those filters do not change it.")
    if cust.empty:
        st.warning("No customers match this Region and Segment selection.")
    else:
        st.plotly_chart(fig_scatter)

with tab3:
    if df.empty:
        st.info("No transactions to display or download.")
    else:
        columns = st.multiselect("Columns to show", list(df.columns), default=list(df.columns))
        if not columns:
            st.warning("Please select at least one column.")
        else:
            table = df[columns].copy()
            if "Date" in columns:
                table["Date"] = table["Date"].dt.date
            st.write(f"{len(table):,} rows match the current filters (click headers to sort).")
            st.dataframe(table, hide_index=True)
            st.download_button("Download filtered data (CSV)", table.to_csv(index=False),
                               file_name="filtered_transactions.csv", mime="text/csv")
