# Summit & Stream Outfitters - Sales Dashboard

ITS 46600 Data Visualization, Final Course Project

Author: Muhammad Saif Ullah (Purdue University Northwest)

Path: A (with an LLM), see `llm_log.md`. I built on the course starter kit and used AI for review and smaller changes.

**Live dashboard:** [Open the dashboard](https://summit-stream-dashboard.streamlit.app)

## What it is

An interactive Streamlit dashboard for a regional sales manager at Summit & Stream Outfitters
(a fictional outdoor retailer). The sales filters update the KPIs, sales charts and data table, so the manager can
answer questions like "how did the West do in 2024?" in a few clicks. The customer
chart uses Region and Customer segment only.

Sales values come from the filtered Transactions sheet (`df`). The customer scatterplot
uses the Customers sheet. The trend uses event dates, and the map uses state population.

![Updated Overview tab](screenshots/overview.jpg)

I ran the revised dashboard on my laptop and checked the overview and both empty-selection warnings. The Customers and Data table screenshots show the earlier build and the same normal chart and table behavior.

## Features

- **Slicers:** Year, Region, Category, Channel, and Customer segment (Customers tab), all
  selected by default, plus a Reset filters button
- **KPI row:** Revenue, Profit, Profit margin, Orders, Return rate
- **Charts:**
  - Weekly revenue line with promotion (grey) and outage (orange) windows
  - Quarterly revenue by category (stacked column, fixed colour per category)
  - Profit margin by subcategory (sorted bar, dashed overall margin)
  - Revenue per 1,000 residents by state (choropleth, a rate not a total)
  - Customer income vs lifetime spend by segment (scatterplot, log scales)
- **Master table:** filtered transactions, column picker, row count, searchable and sortable columns,
  CSV download of the selected columns and filtered rows
- **Edge cases:** friendly messages for an empty filter selection, no matching customers,
  or no columns picked. Data is cached with `@st.cache_data`
- **Accessibility:** Okabe-Ito colour-blind-safe palette, units on every axis

## How to run

```
git clone https://github.com/msaifkhan59/ITS466-Final-Project-Dashboard.git
cd ITS466-Final-Project-Dashboard
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The app opens at http://localhost:8501. Stop it with Ctrl + C.

## Project structure

```
app.py               dashboard code
requirements.txt     packages
data/                DataViz_Midterm_Synthetic_Dataset.xlsx (unchanged)
screenshots/         images used in this README
report/              PDF report
llm_log.md           LLM log (Path A)
```

## Known limitations

- The choropleth downloads US state shapes from Plotly's CDN, so the map needs an internet
  connection. Without one it shows only the colour bar.
- The data ends on Wednesday 2025-12-31, so the last weekly point only covers 3 days and
  dips at the end of the line chart.
- The scatterplot cannot respond to Year, Category or Channel, because the Customers sheet
  has no such columns. This is labeled on the Customers tab.
- State population is the 2023 figure for all years.
- The event shading responds only to the Year filter. Weeks outside the selected years
  are left blank in the revenue chart.

## Next steps

- Prior-year comparison on the KPI cards
- Metric selector for the map (profit margin, return rate)
- Click-to-filter from charts

## Course resources

- ITS 46600 Dashboard Project starter kit and project instructions, snippets S1–S11.
