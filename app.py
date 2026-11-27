
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Customer Engagement & Retention Analytics",
    page_icon="🏦",
    layout="wide"
)

# LOAD DATA
@st.cache_data
def load_data():
    return pd.read_csv("customer_engagement_analysis.csv")

df = load_data()

# DASHBOARD TITLE
st.title("🏦 Customer Engagement & Retention Analytics")
st.markdown("Customer Retention Intelligence Dashboard")
st.divider()

# SIDEBAR NAVIGATION
st.sidebar.title("Dashboard Navigation")

page = st.sidebar.radio(
    "Select Analysis",
    [
        "Overview",
        "Engagement Analysis",
        "Product Utilisation",
        "At-Risk Customers",
        "Relationship Strength"
    ]
)

# --------------------------------------------------
# PAGE 1: OVERVIEW
# --------------------------------------------------

if page == "Overview":

    st.header("Business Overview")

    total_customers = len(df)
    churned = (df["Exited"] == 1).sum()
    retained = (df["Exited"] == 0).sum()

    churn_rate = churned / total_customers * 100
    retention_rate = retained / total_customers * 100

    active = (df["IsActiveMember"] == 1).sum()
    inactive = (df["IsActiveMember"] == 0).sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Customers", f"{total_customers:,}")
    col2.metric("Churned Customers", f"{churned:,}")
    col3.metric("Churn Rate", f"{churn_rate:.2f}%")
    col4.metric("Retention Rate", f"{retention_rate:.2f}%")

    st.divider()
    st.subheader("Customer Engagement Summary")

    col1, col2 = st.columns(2)
    col1.metric("Active Customers", f"{active:,}")
    col2.metric("Inactive Customers", f"{inactive:,}")

    st.divider()
    st.subheader("Customer Churn Distribution")

    chart_data = pd.DataFrame({
        "Customer Status": ["Retained", "Churned"],
        "Customers": [retained, churned]
    })

    st.bar_chart(chart_data.set_index("Customer Status"))

    st.info(
        f"The bank retains {retention_rate:.2f}% of its customers. "
        f"However, {churn_rate:.2f}% have exited. Further engagement "
        "analysis can help identify potential retention opportunities."
    )

# --------------------------------------------------
# PAGE 2: ENGAGEMENT ANALYSIS
# --------------------------------------------------

elif page == "Engagement Analysis":

    st.header("Customer Engagement Analysis")

    st.write(
        "Examine how customer activity status is associated "
        "with customer churn and retention."
    )

    engagement_analysis = df.groupby(
        "IsActiveMember"
    ).agg(
        Total_Customers=("CustomerId", "count"),
        Churned_Customers=("Exited", "sum"),
        Churn_Rate=("Exited", "mean")
    ).reset_index()

    engagement_analysis["Churn_Rate"] *= 100

    engagement_analysis["Engagement_Status"] = (
        engagement_analysis["IsActiveMember"].map({
            1: "Active",
            0: "Inactive"
        })
    )

    active_rate = engagement_analysis.loc[
        engagement_analysis["IsActiveMember"] == 1,
        "Churn_Rate"
    ].iloc[0]

    inactive_rate = engagement_analysis.loc[
        engagement_analysis["IsActiveMember"] == 0,
        "Churn_Rate"
    ].iloc[0]

    difference = inactive_rate - active_rate

    col1, col2, col3 = st.columns(3)
    col1.metric("Active Churn Rate", f"{active_rate:.2f}%")
    col2.metric("Inactive Churn Rate", f"{inactive_rate:.2f}%")
    col3.metric("Churn Rate Difference", f"{difference:.2f} pp")

    st.divider()
    st.subheader("Engagement vs Churn")

    chart_data = engagement_analysis.set_index(
        "Engagement_Status"
    )[["Churn_Rate"]]

    st.bar_chart(chart_data)

    st.subheader("Detailed Engagement Data")

    st.dataframe(
        engagement_analysis[
            [
                "Engagement_Status",
                "Total_Customers",
                "Churned_Customers",
                "Churn_Rate"
            ]
        ].round(2),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        f"Inactive customers have a churn rate {difference:.2f} "
        "percentage points higher than active customers. "
        "This suggests that engagement status is an important "
        "retention indicator."
    )

# --------------------------------------------------
# PAGE 3: PRODUCT UTILISATION
# --------------------------------------------------

elif page == "Product Utilisation":

    st.header("Product Utilisation Analysis")

    st.write(
        "Explore the relationship between the number of "
        "banking products held and customer retention."
    )

    product_analysis = df.groupby(
        "NumOfProducts"
    ).agg(
        Total_Customers=("CustomerId", "count"),
        Churned_Customers=("Exited", "sum"),
        Retained_Customers=("Exited", lambda x: (x == 0).sum()),
        Churn_Rate=("Exited", "mean")
    ).reset_index()

    product_analysis["Churn_Rate"] *= 100

    product_analysis["Retention_Rate"] = (
        100 - product_analysis["Churn_Rate"]
    )

    # KPI CARDS

    best_product_group = product_analysis.loc[
        product_analysis["Retention_Rate"].idxmax()
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Product Groups",
        f"{len(product_analysis)}"
    )

    col2.metric(
        "Best Retention",
        f"{best_product_group['Retention_Rate']:.2f}%"
    )

    col3.metric(
        "Best Product Count",
        f"{int(best_product_group['NumOfProducts'])} products"
    )

    st.divider()

    # RETENTION CHART

    st.subheader("Retention Rate by Product Count")

    st.bar_chart(
        product_analysis.set_index("NumOfProducts")[
            ["Retention_Rate"]
        ]
    )

    # CHURN CHART

    st.subheader("Churn Rate by Product Count")

    st.bar_chart(
        product_analysis.set_index("NumOfProducts")[
            ["Churn_Rate"]
        ]
    )

    # DETAILED TABLE

    st.subheader("Product Utilisation Data")

    st.dataframe(
        product_analysis.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Customers holding two products have the highest "
        "retention rate in this dataset. However, customers "
        "holding three or four products show very high churn. "
        "The bank should investigate these smaller customer "
        "groups before making product-bundling decisions."
    )

# --------------------------------------------------
# PAGE 4: AT-RISK CUSTOMERS
# --------------------------------------------------

elif page == "At-Risk Customers":

    st.header("High-Value Disengaged Customer Detector")

    st.write(
        "Identify retained customers with high account balances "
        "who are currently classified as inactive."
    )

    # Identify the at-risk customer segment
    at_risk = df[
        (df["High_Balance_Customer"] == True) &
        (df["IsActiveMember"] == 0) &
        (df["Exited"] == 0)
    ].copy()

    st.subheader("Customer Filters")

    # Geography filter
    countries = sorted(at_risk["Geography"].dropna().unique())

    selected_countries = st.multiselect(
        "Select Geography",
        countries,
        default=countries
    )

    # Product count filter
    product_options = sorted(
        at_risk["NumOfProducts"].dropna().unique()
    )

    selected_products = st.multiselect(
        "Number of Products",
        product_options,
        default=product_options
    )

    # Balance filter
    minimum_balance = st.slider(
        "Minimum Customer Balance",
        min_value=0,
        max_value=int(at_risk["Balance"].max()),
        value=0,
        step=5000
    )

    # Apply filters
    filtered_customers = at_risk[
        (at_risk["Geography"].isin(selected_countries)) &
        (at_risk["NumOfProducts"].isin(selected_products)) &
        (at_risk["Balance"] >= minimum_balance)
    ]

    st.divider()

    # CUSTOMER KPIs
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "At-Risk Customers",
        f"{len(filtered_customers):,}"
    )

    col2.metric(
        "Average Balance",
        f"{filtered_customers['Balance'].mean():,.2f}"
        if len(filtered_customers) > 0 else "N/A"
    )

    col3.metric(
        "Total Balance",
        f"{filtered_customers['Balance'].sum():,.2f}"
        if len(filtered_customers) > 0 else "N/A"
    )

    st.divider()

    # CUSTOMER TABLE
    st.subheader("Identified Customers")

    display_columns = [
        "CustomerId",
        "Geography",
        "Age",
        "Tenure",
        "Balance",
        "NumOfProducts",
        "HasCrCard",
        "EstimatedSalary"
    ]

    st.dataframe(
        filtered_customers[display_columns].sort_values(
            by="Balance",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    # DOWNLOAD FILTERED DATA
    csv_data = filtered_customers[
        display_columns
    ].to_csv(index=False)

    st.download_button(
        label="Download Customer List",
        data=csv_data,
        file_name="filtered_at_risk_customers.csv",
        mime="text/csv"
    )

    st.info(
        "Business Recommendation: Prioritise relationship "
        "reviews and personalised engagement for these "
        "customers. These customers are potential retention "
        "opportunities, not confirmed future churn cases."
    )

# --------------------------------------------------
# PAGE 5: RELATIONSHIP STRENGTH
# --------------------------------------------------

elif page == "Relationship Strength":

    st.header("Customer Relationship Strength Analysis")

    st.write(
        "Evaluate customer relationships using engagement "
        "status and product breadth."
    )

    # Calculate relationship segment metrics
    relationship_analysis = df.groupby(
        "Relationship_Category"
    ).agg(
        Total_Customers=("CustomerId", "count"),
        Churned_Customers=("Exited", "sum"),
        Retained_Customers=(
            "Exited",
            lambda x: (x == 0).sum()
        ),
        Churn_Rate=("Exited", "mean")
    ).reset_index()

    relationship_analysis["Churn_Rate"] *= 100

    relationship_analysis["Retention_Rate"] = (
        100 - relationship_analysis["Churn_Rate"]
    )

    # Keep segments in the correct order
    category_order = ["Weak", "Moderate", "Strong"]

    relationship_analysis["Relationship_Category"] = pd.Categorical(
        relationship_analysis["Relationship_Category"],
        categories=category_order,
        ordered=True
    )

    relationship_analysis = relationship_analysis.sort_values(
        "Relationship_Category"
    )

    # KPI CARDS
    strong_retention = relationship_analysis.loc[
        relationship_analysis["Relationship_Category"] == "Strong",
        "Retention_Rate"
    ].iloc[0]

    weak_retention = relationship_analysis.loc[
        relationship_analysis["Relationship_Category"] == "Weak",
        "Retention_Rate"
    ].iloc[0]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Weak Relationship Retention",
        f"{weak_retention:.2f}%"
    )

    col2.metric(
        "Strong Relationship Retention",
        f"{strong_retention:.2f}%"
    )

    col3.metric(
        "Retention Difference",
        f"{strong_retention - weak_retention:.2f} pp"
    )

    st.divider()

    # RETENTION CHART
    st.subheader("Retention Rate by Relationship Strength")

    retention_chart = relationship_analysis.set_index(
        "Relationship_Category"
    )[["Retention_Rate"]]

    st.bar_chart(retention_chart)

    # CHURN CHART
    st.subheader("Churn Rate by Relationship Strength")

    churn_chart = relationship_analysis.set_index(
        "Relationship_Category"
    )[["Churn_Rate"]]

    st.bar_chart(churn_chart)

    # CUSTOMER DISTRIBUTION
    st.subheader("Customer Distribution")

    distribution_chart = relationship_analysis.set_index(
        "Relationship_Category"
    )[["Total_Customers"]]

    st.bar_chart(distribution_chart)

    # DETAILED DATA
    st.subheader("Relationship Strength Metrics")

    st.dataframe(
        relationship_analysis.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Business Recommendation: Prioritise customers in the "
        "Weak relationship segment for engagement initiatives. "
        "Explore suitable product recommendations and personalised "
        "relationship support. Monitor Moderate customers to "
        "strengthen their engagement. Avoid assuming that simply "
        "increasing product count will improve retention."
    )

    st.caption(
        "Relationship Strength Index: 0 = Weak, "
        "1 = Moderate, 2 = Strong. This is a project-defined "
        "analytical proxy, not a validated industry score."
    )
