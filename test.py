import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="דאשבורד אינטראקטיבי לדוגמה", layout="wide")

st.title("📊 דאשבורד אינטראקטיבי לדוגמה")

# יצירת נתוני דוגמה
@st.cache_data
def load_data(rows=100):
    np.random.seed(42)
    dates = pd.date_range("2024-01-01", periods=rows)
    data = pd.DataFrame({
        "תאריך": dates,
        "קטגוריה": np.random.choice(['A', 'B', 'C'], size=rows),
        "ערך": np.random.randint(50, 200, size=rows),
        "ציון": np.random.randn(rows).round(2) * 10 + 70,
    })
    return data

df = load_data(200)

# ווידג'ט לסינון לפי קטגוריה
category = st.selectbox("בחר קטגוריה", options=["הכל"] + sorted(df["קטגוריה"].unique().tolist()))
if category != "הכל":
    filtered = df[df["קטגוריה"] == category]
else:
    filtered = df

# ווידג'ט לסינון לפי טווח תאריכים
date_min = filtered["תאריך"].min()
date_max = filtered["תאריך"].max()
date_range = st.slider("בחר טווח תאריכים", min_value=date_min, max_value=date_max,
                      value=(date_min, date_max))
mask = (filtered["תאריך"] >= date_range[0]) & (filtered["תאריך"] <= date_range[1])
filtered = filtered.loc[mask]

# הצגת KPI עיקריים
kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("📅 מספר שורות מוצגות", len(filtered))
kpi2.metric("🔢 ערך ממוצע", f'{filtered["ערך"].mean():.1f}')
kpi3.metric("⭐ ממוצע ציון", f'{filtered["ציון"].mean():.1f}')

st.divider()

# הצגת טבלת נתונים
st.subheader("✅ נתונים מסוננים")
st.dataframe(filtered, use_container_width=True)

# גרף – ערך לפי תאריך
st.subheader("📈 גרף ערך לאורך זמן")
st.line_chart(filtered.set_index("תאריך")["ערך"])