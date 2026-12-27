import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Analytics Studio | Business Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. DESIGN SYSTEM
# =========================================================

BG = "#0B1120"
CARD = "#151F33"
CARD_LIGHT = "#1C2A43"
BORDER = "#2B3B55"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
BLUE = "#60A5FA"
PURPLE = "#A78BFA"
GREEN = "#34D399"
ORANGE = "#FBBF24"

PALETTE = ["#60A5FA", "#A78BFA", "#34D399", "#FBBF24"]

sns.set_theme(
    style="darkgrid",
    context="notebook",
    palette=PALETTE
)

# =========================================================
# 3. CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: linear-gradient(135deg, #0B1120 0%, #111C32 60%, #10172A 100%);
    color: #F1F5F9;
}

/* Remove top decoration and unnecessary menu */
[data-testid="stDecoration"] {
    display: none !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
    box-shadow: none !important;
}

/* Main layout */
.block-container {
    padding-top: 1.8rem;
    padding-bottom: 2rem;
    max-width: 1600px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #101A2E;
    border-right: 1px solid #263750;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #F8FAFC;
}

/* General typography */
h1, h2, h3, h4 {
    color: #F8FAFC !important;
    font-weight: 700 !important;
}

p, label, span {
    color: inherit;
}

/* Hero section */
.hero {
    background: linear-gradient(115deg, #1D4ED8 0%, #6D28D9 65%, #9333EA 100%);
    padding: 32px 36px;
    border-radius: 20px;
    margin-bottom: 28px;
    box-shadow: 0 12px 35px rgba(37, 99, 235, 0.20);
}

.hero h1 {
    font-size: 36px;
    margin: 0;
    color: white !important;
}

.hero p {
    font-size: 15px;
    color: #DBEAFE;
    margin-top: 10px;
    margin-bottom: 0;
}

/* Section heading */
.section-heading {
    font-size: 21px;
    font-weight: 700;
    color: #F8FAFC;
    margin-top: 12px;
    margin-bottom: 16px;
}

/* KPI cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #192943, #223653);
    border: 1px solid #344B6B;
    padding: 20px 22px;
    border-radius: 16px;
    box-shadow: 0 7px 20px rgba(0,0,0,0.16);
    min-height: 120px;
}

[data-testid="stMetricLabel"] {
    color: #A5B4FC !important;
    font-size: 14px;
}

[data-testid="stMetricValue"] {
    color: white !important;
    font-size: 27px;
    font-weight: 700;
}

[data-testid="stMetricDelta"] {
    font-size: 12px;
}

/* Chart cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(21, 31, 51, 0.70);
    border: 1px solid #2B3B55 !important;
    border-radius: 16px;
    padding: 8px;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    background: linear-gradient(100deg, #2563EB, #7C3AED);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    padding: 9px 20px;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: linear-gradient(100deg, #1D4ED8, #6D28D9);
    color: white;
    border: none;
}

/* Select boxes and inputs */
[data-baseweb="select"] > div {
    background-color: #1B2A44;
    border-color: #344B6B;
    border-radius: 9px;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #344B6B;
    border-radius: 12px;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
}

.stTabs [data-baseweb="tab"] {
    background: #192943;
    border-radius: 9px;
    padding: 10px 20px;
}

.stTabs [aria-selected="true"] {
    background: #2563EB !important;
}

/* Dividers */
hr {
    border-color: #2B3B55;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748B;
    padding: 20px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 4. DATA LOADING
# =========================================================

REQUIRED_COLUMNS = [
    "total_bill",
    "tip",
    "sex",
    "smoker",
    "day",
    "time",
    "size"
]


@st.cache_data
def load_demo_data():
    return sns.load_dataset("tips")


def prepare_data(data):

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing:
        raise ValueError(
            "Missing required columns: " + ", ".join(missing)
        )

    data = data.copy()

    for column in ["total_bill", "tip", "size"]:
        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

    data = data.dropna(subset=REQUIRED_COLUMNS)

    data = data[
        (data["total_bill"] >= 0) &
        (data["tip"] >= 0) &
        (data["size"] > 0)
    ].copy()

    for column in ["sex", "smoker", "day", "time"]:
        data[column] = data[column].astype(str)

    return data


# =========================================================
# 5. SIDEBAR
# =========================================================

st.sidebar.markdown(
    """
    <div style="padding:12px 0 5px 0;">
        <h2 style="margin:0;color:#60A5FA;">
            📊 Analytics Studio
        </h2>
        <p style="color:#94A3B8;font-size:11px;letter-spacing:2px;">
            BUSINESS INTELLIGENCE
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()

st.sidebar.markdown("### 🧭 Navigation")

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "🏠 Executive Overview",
        "📈 Relationship Analysis",
        "📊 Category Comparisons",
        "📉 Distribution Analysis",
        "📋 Data Explorer"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown("### 📂 Data Source")

source = st.sidebar.radio(
    "Choose data source",
    ["Demo Dataset", "Upload CSV"]
)

if source == "Demo Dataset":

    raw_data = load_demo_data()

else:

    uploaded_file = st.sidebar.file_uploader(
        "Upload your CSV file",
        type=["csv"]
    )

    if uploaded_file is None:

        st.info(
            "Upload a CSV containing the required columns "
            "to start your analysis."
        )

        st.code(
            "total_bill, tip, sex, smoker, day, time, size"
        )

        st.stop()

    try:
        raw_data = pd.read_csv(uploaded_file)
    except Exception as error:
        st.error(f"Unable to read CSV: {error}")
        st.stop()


try:
    data = prepare_data(raw_data)
except Exception as error:
    st.error(f"Data validation failed: {error}")
    st.stop()


if data.empty:
    st.error("The dataset has no valid records.")
    st.stop()


st.sidebar.divider()

st.sidebar.markdown("### 🎛️ Data Filters")

days = st.sidebar.multiselect(
    "Select Day",
    options=sorted(data["day"].unique()),
    default=sorted(data["day"].unique())
)

genders = st.sidebar.multiselect(
    "Select Gender",
    options=sorted(data["sex"].unique()),
    default=sorted(data["sex"].unique())
)

times = st.sidebar.multiselect(
    "Select Time",
    options=sorted(data["time"].unique()),
    default=sorted(data["time"].unique())
)

smokers = st.sidebar.multiselect(
    "Smoker Status",
    options=sorted(data["smoker"].unique()),
    default=sorted(data["smoker"].unique())
)

st.sidebar.divider()

if st.sidebar.button("🔄 Reset Filters", use_container_width=True):
    st.rerun()

st.sidebar.caption("Developed by Devendra")


# =========================================================
# 6. FILTER DATA
# =========================================================

df = data[
    data["day"].isin(days) &
    data["sex"].isin(genders) &
    data["time"].isin(times) &
    data["smoker"].isin(smokers)
].copy()


# =========================================================
# 7. COMMON HEADER
# =========================================================

st.markdown(
    """
    <div class="hero">
        <h1>📊 Business Analytics Dashboard Devloped By Devendra</h1>
        <p>
            Transform your data into actionable business insights.
            Analyze customer behavior, revenue patterns,
            tipping trends and performance.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 8. KPI METRICS
# =========================================================

st.markdown(
    '<div class="section-heading">Executive Performance Indicators</div>',
    unsafe_allow_html=True
)

total_records = len(df)

total_revenue = df["total_bill"].sum()

average_bill = df["total_bill"].mean()

average_tip = df["tip"].mean()

total_customers = df["size"].sum()

tip_percentage = (
    (df["tip"].sum() / total_revenue) * 100
    if total_revenue > 0 else 0
)

c1, c2, c3, c4, c5 = st.columns(5)

with c1:
    st.metric(
        "📋 Transactions",
        f"{total_records:,}"
    )

with c2:
    st.metric(
        "💰 Total Bill Value",
        f"${total_revenue:,.2f}"
    )

with c3:
    st.metric(
        "🧾 Average Bill",
        f"${average_bill:,.2f}"
    )

with c4:
    st.metric(
        "💵 Average Tip",
        f"${average_tip:,.2f}"
    )

with c5:
    st.metric(
        "👥 Customers",
        f"{total_customers:,}"
    )

st.divider()


# =========================================================
# 9. COMMON CHART FUNCTION
# =========================================================

def display_plot(title, plot_func):

    with st.container(border=True):

        st.markdown(f"### {title}")

        fig, ax = plt.subplots(figsize=(8, 4.5))

        fig.patch.set_facecolor(CARD)
        ax.set_facecolor(CARD)

        plot_func(ax=ax)

        # Axis labels
        ax.tick_params(
            axis="both",
            colors=TEXT,
            labelsize=9
        )

        ax.xaxis.label.set_color(TEXT)
        ax.yaxis.label.set_color(TEXT)

        ax.xaxis.label.set_size(10)
        ax.yaxis.label.set_size(10)

        ax.title.set_color(TEXT)
        ax.title.set_size(12)
        ax.title.set_weight("bold")

        # Grid
        ax.grid(
            color="#475569",
            alpha=0.22,
            linestyle="--"
        )

        # Borders
        for spine in ax.spines.values():
            spine.set_color(BORDER)

        # Legend
        legend = ax.get_legend()

        if legend is not None:
            legend.get_frame().set_facecolor(CARD_LIGHT)
            legend.get_frame().set_edgecolor(BORDER)

            for text_item in legend.get_texts():
                text_item.set_color(TEXT)

            if legend.get_title():
                legend.get_title().set_color(TEXT)

        fig.tight_layout(pad=2)

        st.pyplot(
            fig,
            use_container_width=True
        )

        plt.close(fig)


# =========================================================
# 10. CHART FUNCTIONS
# =========================================================

def scatter_plot(ax):

    sns.scatterplot(
        data=df,
        x="total_bill",
        y="tip",
        hue="time",
        size="size",
        palette=PALETTE,
        sizes=(35, 180),
        alpha=0.85,
        ax=ax
    )

    ax.set_title("Relationship Between Bill and Tip")


def line_plot(ax):

    sns.lineplot(
        data=df,
        x="size",
        y="total_bill",
        hue="sex",
        marker="o",
        errorbar=None,
        linewidth=2.5,
        ax=ax
    )

    ax.set_title("Average Bill by Group Size")


def bar_plot(ax):

    sns.barplot(
        data=df,
        x="day",
        y="total_bill",
        hue="sex",
        errorbar=None,
        palette=PALETTE,
        ax=ax
    )

    ax.set_title("Average Bill by Day and Gender")


def box_plot(ax):

    sns.boxplot(
        data=df,
        x="day",
        y="tip",
        hue="smoker",
        palette=PALETTE,
        ax=ax
    )

    ax.set_title("Tip Distribution by Day")


def violin_plot(ax):

    sns.violinplot(
        data=df,
        x="day",
        y="total_bill",
        hue="time",
        split=False,
        inner="quartile",
        palette=PALETTE,
        ax=ax
    )

    ax.set_title("Bill Distribution by Day and Time")


def count_plot(ax):

    sns.countplot(
        data=df,
        x="day",
        hue="smoker",
        palette=PALETTE,
        ax=ax
    )

    ax.set_title("Transaction Count by Day")


def reg_plot(ax):

    sns.regplot(
        data=df,
        x="total_bill",
        y="tip",
        scatter_kws={
            "s": 45,
            "alpha": 0.65,
            "color": BLUE
        },
        line_kws={
            "color": "#F87171",
            "linewidth": 2.5
        },
        ax=ax
    )

    ax.set_title("Bill and Tip Regression Analysis")


def hist_plot(ax):

    sns.histplot(
        data=df,
        x="total_bill",
        bins=20,
        kde=True,
        color=BLUE,
        alpha=0.75,
        ax=ax
    )

    ax.set_title("Total Bill Frequency Distribution")


def strip_plot(ax):

    sns.stripplot(
        data=df,
        x="day",
        y="tip",
        hue="sex",
        jitter=True,
        dodge=True,
        alpha=0.75,
        palette=PALETTE,
        ax=ax
    )

    ax.set_title("Tip Patterns by Day and Gender")


def kde_plot(ax):

    sns.kdeplot(
        data=df,
        x="total_bill",
        hue="sex",
        fill=True,
        common_norm=False,
        alpha=0.3,
        palette=PALETTE,
        ax=ax
    )

    ax.set_title("Bill Density by Gender")


# =========================================================
# 11. EXECUTIVE OVERVIEW
# =========================================================

if df.empty:

    st.warning(
        "No records match your selected filters. "
        "Please update the filters."
    )

else:

    if page == "🏠 Executive Overview":

        st.markdown(
            '<div class="section-heading">✨ Business Overview</div>',
            unsafe_allow_html=True
        )

        left, right = st.columns(2)

        with left:
            display_plot(
                "Bill vs Tip Analysis",
                scatter_plot
            )

        with right:
            display_plot(
                "Transaction Count by Day",
                count_plot
            )

        left, right = st.columns(2)

        with left:
            display_plot(
                "Average Bill by Day",
                bar_plot
            )

        with right:
            display_plot(
                "Bill Distribution",
                hist_plot
            )

        # Additional business insights

        st.markdown("### 💡 Business Insights")

        best_day = (
            df.groupby("day")["total_bill"]
            .mean()
            .idxmax()
        )

        busiest_day = df["day"].value_counts().idxmax()

        highest_tip_day = (
            df.groupby("day")["tip"]
            .mean()
            .idxmax()
        )

        a, b, c = st.columns(3)

        with a:
            st.info(
                f"🏆 Highest average bill: **{best_day}**"
            )

        with b:
            st.info(
                f"👥 Busiest transaction day: **{busiest_day}**"
            )

        with c:
            st.info(
                f"💰 Highest average tip day: **{highest_tip_day}**"
            )


    # =====================================================
    # 12. RELATIONSHIP ANALYSIS
    # =====================================================

    elif page == "📈 Relationship Analysis":

        st.markdown("### 📈 Relationship Analysis")

        left, right = st.columns(2)

        with left:
            display_plot(
                "Scatter Plot",
                scatter_plot
            )

        with right:
            display_plot(
                "Regression Analysis",
                reg_plot
            )

        display_plot(
            "Average Bill by Group Size",
            line_plot
        )


    # =====================================================
    # 13. CATEGORY COMPARISONS
    # =====================================================

    elif page == "📊 Category Comparisons":

        st.markdown("### 📊 Category Comparisons")

        left, right = st.columns(2)

        with left:
            display_plot(
                "Average Bill Comparison",
                bar_plot
            )

        with right:
            display_plot(
                "Transaction Count",
                count_plot
            )

        display_plot(
            "Tips by Day and Gender",
            strip_plot
        )


    # =====================================================
    # 14. DISTRIBUTION ANALYSIS
    # =====================================================

    elif page == "📉 Distribution Analysis":

        st.markdown("### 📉 Statistical Distribution Analysis")

        left, right = st.columns(2)

        with left:
            display_plot(
                "Histogram",
                hist_plot
            )

        with right:
            display_plot(
                "KDE Distribution",
                kde_plot
            )

        left, right = st.columns(2)

        with left:
            display_plot(
                "Box Plot",
                box_plot
            )

        with right:
            display_plot(
                "Violin Plot",
                violin_plot
            )


    # =====================================================
    # 15. DATA EXPLORER
    # =====================================================

    elif page == "📋 Data Explorer":

        st.markdown("### 📋 Dataset Explorer")

        tab1, tab2, tab3 = st.tabs(
            [
                "Dataset",
                "Statistical Summary",
                "Business Summary"
            ]
        )

        with tab1:

            st.markdown("#### Filtered Records")

            st.dataframe(
                df,
                use_container_width=True,
                height=420,
                hide_index=True
            )

            st.download_button(
                label="⬇️ Download Filtered Dataset",
                data=df.to_csv(index=False).encode("utf-8"),
                file_name="filtered_dataset.csv",
                mime="text/csv"
            )

        with tab2:

            st.markdown("#### Statistical Summary")

            st.dataframe(
                df.describe(),
                use_container_width=True
            )

        with tab3:

            st.markdown("#### Business Summary")

            summary = df.groupby("day").agg(
                Transactions=("total_bill", "count"),
                Total_Bill=("total_bill", "sum"),
                Average_Bill=("total_bill", "mean"),
                Average_Tip=("tip", "mean"),
                Customers=("size", "sum")
            ).round(2).reset_index()

            st.dataframe(
                summary,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                label="⬇️ Download Business Summary",
                data=summary.to_csv(index=False).encode("utf-8"),
                file_name="business_summary.csv",
                mime="text/csv"
            )


# =========================================================
# 16. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        <p>
            Built with Python | Streamlit | Pandas |
            Seaborn | Matplotlib
        </p>
        <p>
            © 2026 Analytics Studio |
            Developed by Devendra
        </p>
        <p>
            Turning Data into Business Intelligence
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
