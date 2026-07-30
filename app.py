import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(page_title="Flipkart Mobiles EDA Dashboard", layout="wide")

st.title("📱 Flipkart Mobiles Portfolio - EDA Dashboard")
st.markdown("Interactive dashboard for exploring the Flipkart mobiles dataset.")

# ----------------------------
# Data Loading + Cleaning (cached)
# ----------------------------
@st.cache_data
def load_data(path="flipkart_mobiles_portfolio_dataset.csv"):
    df = pd.read_csv(path)

    # Data Transformation
    df["Brand"] = df["Brand"].astype("category")
    df["Color"] = df["Color"].astype(str)
    df["Model"] = df["Model"].astype("object")
    df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
    df["Storage"] = df["Storage"].astype(str).str.extract(r"(\d+)").astype(float)
    df["RAM"] = df["RAM"].astype(str).str.extract(r"(\d+)").astype(float)
    df["Battery"] = df["Battery"].astype(str).str.extract(r"(\d+)").astype(float)
    df["Display_Size"] = df["Display_Size"].astype(str).str.extract(r"(\d+\.?\d*)").astype(float)

    # Missing value handling
    df["Model"] = df["Model"].fillna("Unknown")
    df["Color"] = df["Color"].fillna("Not Specified")
    df["Storage"] = df["Storage"].fillna(df["Storage"].median())
    df["RAM"] = df["RAM"].fillna(df["RAM"].median())
    df["Battery"] = df["Battery"].fillna(df["Battery"].median())
    df["Display_Size"] = df["Display_Size"].fillna(df["Display_Size"].median())
    df["Rating"] = df["Rating"].fillna(df["Rating"].median())

    # Rename for readability
    df.rename(columns={
        "Brand": "Phone Brand",
        "Model": "Model Name",
        "Color": "Color Variant",
        "Storage": "Storage (GB)",
        "RAM": "RAM (GB)",
        "Battery": "Battery (mAh)",
        "Display_Size": "Display Size (inches)",
        "Rating": "User Rating"
    }, inplace=True)

    return df


df = load_data()

# ----------------------------
# Sidebar Filters
# ----------------------------
st.sidebar.header("🔎 Filters")

brands = sorted(df["Phone Brand"].dropna().unique().tolist())
selected_brands = st.sidebar.multiselect("Phone Brand", brands, default=brands)

price_min, price_max = int(df["Selling Price"].min()), int(df["Selling Price"].max())
selected_price = st.sidebar.slider("Selling Price Range (₹)", price_min, price_max, (price_min, price_max))

ram_options = sorted(df["RAM (GB)"].dropna().unique().tolist())
selected_ram = st.sidebar.multiselect("RAM (GB)", ram_options, default=ram_options)

filtered_df = df[
    (df["Phone Brand"].isin(selected_brands)) &
    (df["Selling Price"].between(selected_price[0], selected_price[1])) &
    (df["RAM (GB)"].isin(selected_ram))
]

st.sidebar.markdown(f"**Rows after filter:** {filtered_df.shape[0]}")

selected_ram_str = ", ".join(str(r) for r in sorted(selected_ram)) if selected_ram else "None"

# ----------------------------
# KPIs
# ----------------------------
st.markdown(
    f"**Selected RAM:** {selected_ram_str} GB &nbsp;|&nbsp; "
    f"**Price Range:** ₹{selected_price[0]:,} – ₹{selected_price[1]:,}"
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Phones", filtered_df.shape[0])
col2.metric("Avg Price", f"₹{filtered_df['Selling Price'].mean():,.0f}")
col3.metric("Avg Rating", f"{filtered_df['User Rating'].mean():.2f}")
col4.metric("Brands", filtered_df["Phone Brand"].nunique())

st.divider()

# ----------------------------
# Raw Data Preview
# ----------------------------
with st.expander("📄 View Raw Data"):
    st.dataframe(filtered_df, use_container_width=True)

# ----------------------------
# Tabs for Analysis Sections
# ----------------------------
tab1, tab2, tab3, tab4 = st.tabs(
    ["Ratings", "Pricing", "Hardware Specs", "Correlations"]
)

with tab1:
    st.subheader("Distribution of User Ratings")
    fig, ax = plt.subplots(figsize=(8, 4))
    sns.histplot(filtered_df["User Rating"], bins=20, kde=True, color="skyblue", ax=ax)
    ax.set_xlabel("Rating")
    ax.set_ylabel("Count")
    st.pyplot(fig)

    st.subheader("Top 10 Brands by Average Rating")
    brand_rating = (
        filtered_df.groupby("Phone Brand", observed=True)
        .agg(Average_Rating=("User Rating", "mean"), Total_Phones=("Phone Brand", "count"))
        .reset_index()
        .sort_values("Average_Rating", ascending=False)
        .head(10)
    )
    st.dataframe(brand_rating, use_container_width=True)

    st.subheader("Rating Spread - Top 5 Brands")
    top_5_brands = filtered_df["Phone Brand"].value_counts().head(5).index
    fig2, ax2 = plt.subplots(figsize=(9, 5))
    sns.boxplot(data=filtered_df[filtered_df["Phone Brand"].isin(top_5_brands)],
                x="Phone Brand", y="User Rating", ax=ax2)
    st.pyplot(fig2)

with tab2:
    st.subheader("Selling Price Distribution")
    fig3, ax3 = plt.subplots(figsize=(8, 4))
    sns.histplot(filtered_df["Selling Price"], bins=30, kde=True, ax=ax3)
    st.pyplot(fig3)

    st.subheader("Brands Ranked by Average Selling Price (High → Low)")
    brand_price = (
        filtered_df.groupby("Phone Brand", observed=True)["Selling Price"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
        .rename(columns={"Selling Price": "Average Selling Price (₹)"})
    )
    brand_price["Average Selling Price (₹)"] = brand_price["Average Selling Price (₹)"].round(0).astype(int)
    brand_price.index = brand_price.index + 1
    st.dataframe(brand_price, use_container_width=True)

with tab3:
    st.subheader("Battery Capacity Count")
    fig5, ax5 = plt.subplots(figsize=(9, 4))
    sns.countplot(x="Battery (mAh)", data=filtered_df, ax=ax5)
    plt.xticks(rotation=45)
    st.pyplot(fig5)

    st.subheader("Storage Options Count")
    fig6, ax6 = plt.subplots(figsize=(9, 4))
    sns.countplot(x="Storage (GB)", data=filtered_df, ax=ax6)
    st.pyplot(fig6)

    st.subheader("RAM vs User Rating by Brand")
    fig7, ax7 = plt.subplots(figsize=(8, 5))
    sns.scatterplot(x="RAM (GB)", y="User Rating", data=filtered_df, hue="Phone Brand", ax=ax7)
    ax7.legend(bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=7)
    st.pyplot(fig7)

with tab4:
    st.subheader("Correlation Heatmap of Numeric Features")
    numeric_df = filtered_df.select_dtypes(include=["int64", "float64"])
    fig8, ax8 = plt.subplots(figsize=(8, 5))
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f", ax=ax8)
    st.pyplot(fig8)

    st.subheader("RAM vs Storage (bubble = Battery)")
    fig9, ax9 = plt.subplots(figsize=(8, 6))
    sns.scatterplot(data=filtered_df, x="RAM (GB)", y="Storage (GB)",
                     size="Battery (mAh)", hue="Phone Brand", alpha=0.7, ax=ax9)
    ax9.legend(bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=6)
    st.pyplot(fig9)

st.divider()
st.caption("Built with Streamlit • Data source: Flipkart Mobiles Portfolio Dataset")
