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
## Actionable Business Recommendations
1. **Protect Profit Margins on High-Sales Sub-Categories:** Monitor sub-categories with strong sales volume but lower profit margins (such as discounting-sensitive categories), and review promotional discount thresholds so higher revenue translates into stronger net profit.
2. **Focus Retention & Upselling on Top-Performing Regions & Segments:** Target high-performing regions and customer segments (such as Consumer, Corporate, and Home Office) with tailored repeat-purchase offers and bundled products to increase order value.
3. **Investigate Low-Margin / Loss-Making Orders Early:** Use the interactive filters, drill-down views, and exported CSV data to isolate orders or sub-categories dragging down profitability and adjust shipping, pricing, or inventory allocation accordingly.

