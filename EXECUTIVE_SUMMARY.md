# Executive Summary
## Customer Engagement & Product Utilization Analytics for Retention Strategy


### 1. Project Overview

This project analyses customer engagement, product ownership and retention patterns within a European banking customer dataset. The primary objective is to understand the factors associated with customer churn, identify disengaged customer segments and develop data-driven recommendations to support customer retention strategies.

The analysis uses 10,000 customer records from France, Germany and Spain, applying Python-based exploratory data analysis and KPI evaluation.

### 2. Business Problem

Customer attrition presents a challenge for banks seeking to maintain long-term customer relationships. Customers who become less engaged may be more likely to leave, while high-value customers who show signs of disengagement may represent an important retention opportunity.

This project examines how engagement levels, product count and customer balance relate to retention, with the aim of identifying customer segments that require greater attention.

### 3. Key Findings

**Overall Customer Retention**
- Total customers analysed: 10,000
- Retained customers: 7,963
- Churned customers: 2,037
- Overall retention rate: 79.63%
- Overall churn rate: 20.37%

**Customer Engagement**
- Active customer churn rate: 14.27%
- Inactive customer churn rate: 26.85%
- Inactive customers experienced approximately 1.88 times the churn rate of active customers.
- Engagement Retention Ratio: 1.172

**Product Utilization**
- One-product customers: 72.29% retention.
- Two-product customers: 92.42% retention.
- Three-product customers: 17.29% retention.
- Four-product customers: 0% retention.

The findings indicate that the relationship between product count and retention is not linear. The three- and four-product segments require further investigation because of their relatively small sample sizes.

**High-Balance Customer Disengagement**
- High-balance customers identified: 1,596
- Inactive high-balance customers: 784
- High-Balance Disengagement Rate: 49.12%
- Already churned inactive high-balance customers: 240
- Retained inactive high-balance customers: 544
- Average balance of retained disengaged customers: 157,598.27 monetary units.

This segment represents a potential opportunity for targeted retention initiatives.

**Credit Card Ownership**
- Retention among credit card holders: 79.82%
- Retention among non-cardholders: 79.19%

The small difference suggests that credit card ownership alone does not provide a strong indication of customer loyalty.

**Relationship Strength**
The project-defined Relationship Strength Index produced the following retention rates:

- Weak: 63.35%
- Moderate: 82.36%
- Strong: 90.34%

Customers classified as having stronger relationships demonstrated higher retention rates.

### 4. Business Recommendations

Based on the findings, the following actions are recommended:

1. **Targeted Customer Engagement:** Introduce personalised engagement initiatives for inactive customers, particularly those with higher account balances.
2. **High-Value Customer Retention:** Prioritise the 544 retained, inactive high-balance customers for relationship reviews and relevant banking offers.
3. **Product Strategy Evaluation:** Investigate the unusually high churn among customers with three or four products before designing product-bundling strategies.
4. **Improved Engagement Measurement:** Track transaction frequency, digital banking activity and actual product usage to gain a more detailed understanding of customer engagement.
5. **Continuous KPI Monitoring:** Monitor retention, churn and relationship-strength indicators to identify changing customer behaviour.

### 5. Conclusion

The analysis highlights the importance of customer engagement and relationship strength in understanding banking customer retention. Inactive customers demonstrate higher churn rates, while the identification of 544 retained, inactive high-balance customers provides a practical starting point for targeted retention efforts.

By combining customer segmentation, KPI monitoring and personalised engagement strategies, banking stakeholders can make more informed decisions to strengthen customer relationships and improve retention outcomes.

### 6. Scope and Limitations

This project is based on descriptive and exploratory analysis. The dataset does not contain detailed transaction activity, actual product usage, digital banking behaviour or customer satisfaction information. Customer balance is treated as a proxy for financial value rather than profitability.

The findings indicate associations and patterns, not causation or predictions of future churn. The Relationship Strength Index is a project-defined analytical measure.

### Project Dashboard

**Live Streamlit Dashboard:**  
https://customer-engagement-retention-analytics-lxshywqc5tnce3r2rx6rng.streamlit.app/

**GitHub Repository:**  
https://github.com/Abinaya-analytics-commits/customer-engagement-retention-analytics
