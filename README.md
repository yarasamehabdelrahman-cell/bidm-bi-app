# Superstore Executive BI Dashboard

An interactive Business Intelligence (BI) web application built with **Streamlit**, **Plotly**, and **Pandas** to analyze Superstore sales performance, profitability, profit margins, and order trends across regions, categories, customer segments, and dates.

## Project Overview
This dashboard turns raw transactional retail data (`data/sales.csv`) into an interactive analytical tool for exploring revenue vs. profit, identifying high-performing and low-margin segments, filtering data dynamically, and exporting filtered subsets for further analysis.

## Interactive Filters
- **Region Filter:** Filter performance across store regions (e.g., Central, East, South, West).
- **Category Filter:** Focus on specific product categories (e.g., Furniture, Office Supplies, Technology).
- **Segment Filter:** Compare customer segments (Consumer, Corporate, Home Office).
- **Date Range Filter:** Slice sales and profitability over custom order date ranges, with an empty-state warning if no records match the selected filters.

## Visualizations & BI Components
- **KPI Summary Cards:** Display total sales, total profit, profit margin percentage, and unique order counts for the active filter selection.
- **Trend Visuals (Plotly):** Track sales and profitability over time by month/period.
- **Comparison Visuals (Plotly):** Compare revenue and profit across categories, regions, or segments.
- **Relationship / Breakdown Visuals (Plotly):** Explore profitability patterns (such as sales vs. profit or margin performance) alongside an interactive filtered data table and CSV download option.

## Live Demo
- **Streamlit Community Cloud URL:** `https://bidm-bi-app-ftwtrtwpfuppws3bfnh7sf.streamlit.app/`
- **GitHub Repository:** `https://github.com/yarasamehabdelrahman-cell/bidm-bi-app`

