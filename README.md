# Customer Engagement & Product Utilization Analytics for Retention Strategy

## Project Overview

This project analyses customer engagement, product ownership and customer retention patterns in a European banking dataset. The objective is to identify customer segments associated with higher churn risk and develop data-driven recommendations to strengthen customer relationships and improve retention.

The analysis focuses on understanding how customer activity and product depth relate to retention, with particular attention to high-balance customers who are inactive.

## Business Problem

Customer churn can affect a bank's long-term customer relationships and revenue opportunities. Identifying customers who may be disengaging allows banks to develop more targeted retention strategies.

This project investigates:

- Whether inactive customers have higher churn rates.
- How the number of products held relates to customer retention.
- Whether high-balance customers show signs of disengagement.
- Whether credit card ownership is associated with stronger retention.
- How engagement and product depth together reflect relationship strength.

## Project Objectives

1. Analyse customer engagement and churn patterns.
2. Evaluate the relationship between product count and customer retention.
3. Identify high-balance, inactive customers who may require retention attention.
4. Develop key performance indicators (KPIs) to assess customer relationships.
5. Provide actionable recommendations for banking stakeholders.

## Dataset

The project uses a European banking customer dataset containing **10,000 customer records and 14 columns**.

Key attributes include:

- Customer demographics: Age, Gender and Geography.
- Financial information: Balance, Credit Score and Estimated Salary.
- Banking relationship information: Tenure, Number of Products and Credit Card Ownership.
- Engagement indicator: Active Member status.
- Target variable: Customer Exit status.

The dataset covers customers from France, Germany and Spain.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Google Colab
- Streamlit

## Key Performance Indicators (KPIs)

| KPI | Definition |
|---|---|
| Engagement Retention Ratio | Active customer retention rate divided by inactive customer retention rate. |
| Product Depth Index | Retention rates analysed across different product-count groups. |
| High-Balance Disengagement Rate | Percentage of high-balance customers who are inactive. |
| Credit Card Stickiness Score | Retention rate among customers who own a credit card. |
| Relationship Strength Index | A project-defined score combining engagement and product depth. |

## Key Findings

### 1. Overall Customer Churn

- Total customers: 10,000
- Retained customers: 7,963
- Churned customers: 2,037
- Overall churn rate: 20.37%

### 2. Customer Engagement and Retention

- Active customer churn rate: 14.27%
- Inactive customer churn rate: 26.85%
- Inactive customers experienced approximately 1.88 times the churn rate of active customers.
- Engagement Retention Ratio: 1.172

### 3. Product Count and Retention

| Number of Products | Retention Rate |
|---|---:|
| 1 product | 72.29% |
| 2 products | 92.42% |
| 3 products | 17.29% |
| 4 products | 0.00% |

The relationship is not linear. Customers with three or four products showed particularly high churn rates, although these groups were relatively small.

### 4. High-Balance Customer Disengagement

- High-balance customers identified: 1,596
- Inactive high-balance customers: 784
- High-Balance Disengagement Rate: 49.12%
- Churn rate among inactive high-balance customers: 30.61%

This segment represents an important opportunity for targeted customer engagement and retention initiatives.

### 5. Credit Card Ownership and Retention

- Retention among credit card holders: 79.82%
- Retention among customers without credit cards: 79.19%

The difference is small, suggesting that credit card ownership alone is not a strong indicator of customer loyalty. Ownership should not be confused with actual card usage.

### 6. Relationship Strength Index

| Relationship Category | Retention Rate |
|---|---:|
| Weak | 63.35% |
| Moderate | 82.36% |
| Strong | 90.34% |

Customers classified as having stronger relationships showed higher retention rates.

## Business Recommendations

Based on the analysis:

- Introduce targeted engagement campaigns for inactive customers.
- Prioritise high-balance inactive customers for personalised retention outreach.
- Investigate why customers with three or four products show unusually high churn.
- Encourage meaningful product adoption based on customer needs rather than simply increasing product ownership.
- Monitor engagement and retention KPIs regularly.
- Improve customer relationship management through personalised banking services.

## Project Deliverables

- Exploratory Data Analysis (EDA)
- Customer engagement and retention analysis
- KPI calculations
- High-value disengaged customer identification
- Research report
- Streamlit dashboard
- [Executive Summary](EXECUTIVE_SUMMARY.md)
- [Detailed Research Report](Customer_Engagement_Product_Utilization_Research_Report_No_Cover.docx)
- [Google Colab Analysis Notebook](Customer_Engagement_Retention_Analytics.ipynb)
- [Live Streamlit Dashboard](https://customer-engagement-retention-analytics-lxshywqc5tnce3r2rx6rng.streamlit.app/)

## Limitations

- The dataset contains a general active-member indicator rather than detailed transaction or digital banking activity.
- Credit card ownership does not indicate actual card usage.
- Product count does not identify individual products or measure their usage.
- Customer balance is used as a proxy for financial value, not actual profitability.
- The analysis identifies associations and patterns; it does not establish causation or predict future churn.

## Conclusion

The analysis highlights the importance of customer engagement and relationship depth in understanding retention patterns. Inactive customers and high-balance disengaged customers represent important segments for targeted retention strategies.

The findings can help banking stakeholders better understand customer behaviour and make more informed decisions about engagement initiatives.
