# Drug Marketing Campaign Strategy Analysis (NZT-48)

![Dashboard Preview](dashboard_preview.png)

## 📌 Project Overview
This project provides a data-driven evaluation of the marketing strategy for **NZT-48**, a flagship pharmaceutical drug used to treat chronic Lyme disease. The goal is to quantify the effectiveness of three distinct marketing strategies and assess the commercial impact of a new competitor's entry into the market in mid-2015.

### 🎯 Key Objectives
1.  **Marketing Attribution**: Determine the dollar-value of sales attributable to `Strategy 1`, `Strategy 2`, and `Strategy 3`.
2.  **Competitor Impact Analysis**: Quantify the potential loss (or change) in sales following the entrance of a competitor drug in June 2015.
3.  **Sales Activity Optimization**: Evaluate the impact of sales visits on revenue to guide future resource allocation.

## 📊 Key Findings
-   **Strategy 2 is the primary driver**: Attributing over **$1.33 Billion** in sales, Strategy 2 significantly outperforms other initiatives.
-   **High ROI on Sales Visits**: `SalesVisit 4` showed a particularly strong positive correlation with sales, indicating high effectiveness.
-   **Resilient Growth**: While a competitor entered in mid-2015, the drug maintained a strong upward sales trend, though the rate of growth showed a slight (non-significant) deceleration.
-   **Account Size Correlation**: Larger accounts (`accSize`) consistently drive higher sales, as expected, but marketing activity remains a critical multiplier.

## 🛠️ Tech Stack
-   **Language**: Python 3.x
-   **Libraries**: Pandas, NumPy, Statsmodels (OLS Regression), Matplotlib, Seaborn
-   **Analysis Method**: Interrupted Time Series (ITS) modeling to isolate competitor impact from natural market growth.

## 📂 Repository Structure
-   `analysis.py`: End-to-end Python script for data cleaning, EDA, and statistical modeling.
-   `data_drug.csv`: Raw transactional and marketing activity data.
-   `NZT-48_Marketing_Brief.docx`: The original business challenge and dataset description.
-   `processed_drug_data.csv`: Cleaned dataset with engineered features (Trend, Post-Competitor indicators).
-   `attribution_results.csv`: Final dollar-value attribution for each strategy.
-   `sales_trend.png`: Visualization of sales over time with the competitor entry marker.
-   `attribution_summary.png`: Visual summary of sales attributed to each strategy.

## 🚀 How to Run
1.  Ensure you have the dependencies installed:
    ```bash
    pip install pandas matplotlib seaborn statsmodels
    ```
2.  Run the analysis script:
    ```bash
    python analysis.py
    ```

## 📈 Future Recommendations
-   **Scale Strategy 2**: Reallocate budget from Strategy 1 and 3 towards Strategy 2 to maximize ROI.
-   **Optimize Sales Visits**: Focus on high-impact visit types (Visit 4) while reviewing the effectiveness of Visit 5, which showed diminishing returns.
-   **Competitive Defensive Strategy**: Monitor the growth rate closely; if the `trend_post` deceleration becomes significant, consider the switching strategy mentioned in the brief.

---
**Author**: Devika Yanamala  
**Role**: Data Scientist / Analyst  
**Context**: Portfolio Project for UK Job Market
