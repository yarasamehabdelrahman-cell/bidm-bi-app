import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from pathlib import Path

# ---------- 1. إعداد الصفحة ----------
st.set_page_config(page_title="Superstore BI Dashboard", layout="wide")
st.title("📊 Superstore Executive BI Dashboard")

# ---------- 2. تحميل الداتا (مسار نسبي + cache) ----------
@st.cache_data
def load_data():
    path = Path(__file__).parent / "data" / "sales.csv"
    df = pd.read_csv(path, encoding="latin-1")
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
    return df

df = load_data()
overall_margin = df["Profit"].sum() / df["Sales"].sum() * 100

# ---------- 3. الفلاتر (Dice) ----------
# ---------- 3. الفلاتر (Dice) ----------
st.sidebar.header("🔎 Filters")

ALL_REGIONS = sorted(df["Region"].unique())
ALL_CATEGORIES = sorted(df["Category"].unique())
ALL_SEGMENTS = sorted(df["Segment"].unique())
MIN_DATE = df["Order Date"].min().date()
MAX_DATE = df["Order Date"].max().date()

# القيم الافتراضية في session_state (عشان الأزرار تقدر تغيرها)
defaults = {
    "regions": ALL_REGIONS,
    "categories": ALL_CATEGORIES,
    "segments": ALL_SEGMENTS,
    "date_range": (MIN_DATE, MAX_DATE),
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

def reset_filters():
    for key, value in defaults.items():
        st.session_state[key] = value

st.sidebar.button("🔄 Reset all filters", on_click=reset_filters, width="stretch")

# Region: Pills (أزرار قابلة للضغط)
st.sidebar.caption("Region (اضغطي لتشغيل/إيقاف)")
regions = st.sidebar.pills("Region", ALL_REGIONS, selection_mode="multi",
                           key="regions", label_visibility="collapsed")

# Category
st.sidebar.caption("Category")
categories = st.sidebar.pills("Category", ALL_CATEGORIES, selection_mode="multi",
                              key="categories", label_visibility="collapsed")

# Segment
st.sidebar.caption("Segment")
segments = st.sidebar.pills("Segment", ALL_SEGMENTS, selection_mode="multi",
                            key="segments", label_visibility="collapsed")

date_range = st.sidebar.date_input(
    "Order Date Range",
    min_value=MIN_DATE,
    max_value=MAX_DATE,
    key="date_range",
)

# ---------- 3b. عناصر التحكم الديناميكية ----------
st.sidebar.header("⚙️ Dashboard Controls")
metric = st.sidebar.radio("Metric to analyze", ["Sales", "Profit", "Quantity"])
granularity = st.sidebar.selectbox("Time granularity", ["Month", "Quarter", "Year"])
top_n = st.sidebar.slider("Top N states", min_value=3, max_value=20, value=10)

if len(date_range) != 2:
    st.info("اختاري تاريخ البداية والنهاية من الشريط الجانبي.")
    st.stop()

start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
filtered = df[
    df["Region"].isin(regions)
    & df["Category"].isin(categories)
    & df["Segment"].isin(segments)
    & (df["Order Date"] >= start)
    & (df["Order Date"] <= end)
].copy()

if filtered.empty:
    st.warning("⚠️ مفيش بيانات بالفلاتر دي، غيري الاختيارات.")
    st.stop()

st.sidebar.success(f"📌 {len(filtered):,} rows of {len(df):,} match your filters")
# ---------- 4. KPI Cards ----------
total_sales = filtered["Sales"].sum()
total_profit = filtered["Profit"].sum()
margin = total_profit / total_sales * 100
orders = filtered["Order ID"].nunique()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Sales", f"${total_sales:,.0f}")
k2.metric("Total Profit", f"${total_profit:,.0f}")
k3.metric("Profit Margin", f"{margin:.1f}%",
          f"{margin - overall_margin:+.1f} pts vs overall")
k4.metric("Orders", f"{orders:,}")

# ---------- 5. Insight تلقائي ----------
sub_all = filtered.groupby("Sub-Category", as_index=False)[["Sales", "Profit"]].sum()
worst = sub_all.sort_values("Profit").iloc[0]
best_region = filtered.groupby("Region")["Profit"].sum().idxmax()

if margin < overall_margin:
    st.warning(f"⚠️ الهامش ({margin:.1f}%) أقل من المتوسط العام ({overall_margin:.1f}%). "
               f"أضعف Sub-Category: {worst['Sub-Category']} (ربح ${worst['Profit']:,.0f}).")
else:
    st.success(f"✅ الهامش ({margin:.1f}%) أعلى من المتوسط العام. "
               f"أفضل Region ربحًا: {best_region}.")

st.divider()

# ---------- 6. Tabs ----------
tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "🔍 Drill-Down", "🎯 Relationships", "🗂️ Data"])

# ===== Tab 1: Overview =====
with tab1:
    c1, c2 = st.columns(2)

    # Trend (Roll-Up حسب الفترة المختارة)
    freq = {"Month": "M", "Quarter": "Q", "Year": "Y"}[granularity]
    filtered["Period"] = filtered["Order Date"].dt.to_period(freq).dt.to_timestamp()
    trend = filtered.groupby("Period", as_index=False)[metric].sum()
    fig1 = px.line(trend, x="Period", y=metric, markers=True,
                   title=f"{metric} by {granularity}", template="plotly_dark")
    c1.plotly_chart(fig1, width="stretch")

    # Comparison حسب المقياس المختار
    sub = filtered.groupby("Sub-Category", as_index=False)[metric].sum().sort_values(metric)
    fig2 = px.bar(sub, x=metric, y="Sub-Category", orientation="h",
                  color=metric, color_continuous_scale="Tealgrn",
                  title=f"{metric} by Sub-Category", template="plotly_dark")
    c2.plotly_chart(fig2, width="stretch")

    c3, c4 = st.columns(2)

    # Top N states
    states = (filtered.groupby("State", as_index=False)[metric].sum()
              .sort_values(metric, ascending=False).head(top_n).sort_values(metric))
    fig3 = px.bar(states, x=metric, y="State", orientation="h",
                  title=f"Top {top_n} States by {metric}", template="plotly_dark")
    c3.plotly_chart(fig3, width="stretch")

    # Part-to-whole
    reg = filtered.groupby("Region", as_index=False)[metric].sum()
    reg[metric] = reg[metric].clip(lower=0)
    fig4 = px.pie(reg, names="Region", values=metric, hole=0.5,
                  title=f"{metric} Share by Region", template="plotly_dark")
    c4.plotly_chart(fig4, width="stretch")

# ===== Tab 2: Drill-Down =====
with tab2:
    st.caption("اضغطي على أي قطاع في الدايرة عشان تنزلي مستوى أعمق (Region → Category → Sub-Category).")
    leaf = filtered.groupby(["Region", "Category", "Sub-Category"], as_index=False)[["Sales", "Profit"]].sum()
    leaf["Margin %"] = leaf["Profit"] / leaf["Sales"] * 100
    fig5 = px.sunburst(leaf, path=["Region", "Category", "Sub-Category"], values="Sales",
                       color="Margin %", color_continuous_scale="RdYlGn",
                       color_continuous_midpoint=0, template="plotly_dark",
                       title="Sales (size) colored by Profit Margin %")
    fig5.update_layout(height=600)
    st.plotly_chart(fig5, width="stretch")

# ===== Tab 3: Relationships =====
with tab3:
    fig6 = px.scatter(filtered, x="Discount", y="Profit", color="Category",
                      opacity=0.5, title="Does Discount Hurt Profit?",
                      template="plotly_dark")
    # خط اتجاه بـ numpy بدل scipy/statsmodels
    if filtered["Discount"].nunique() > 1:
        slope, intercept = np.polyfit(filtered["Discount"], filtered["Profit"], 1)
        xs = np.array([filtered["Discount"].min(), filtered["Discount"].max()])
        fig6.add_trace(go.Scatter(x=xs, y=slope * xs + intercept, mode="lines",
                                  name="Trend (OLS)",
                                  line=dict(color="white", dash="dash")))
    st.plotly_chart(fig6, width="stretch")

# ===== Tab 4: Data =====
with tab4:
    st.dataframe(filtered.drop(columns=["Period"], errors="ignore"),
                 width="stretch", hide_index=True)
    st.download_button("⬇️ Download filtered CSV",
                       filtered.drop(columns=["Period"], errors="ignore")
                       .to_csv(index=False).encode("utf-8"),
                       "filtered_data.csv", "text/csv")