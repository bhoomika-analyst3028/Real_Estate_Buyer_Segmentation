# Machine Learning Based Buyer Segmentation and Investment Profiling for Real Estate Market Intelligence

## Project Overview
This project focuses on analyzing real estate buyer behaviour and identifying meaningful customer segments using machine learning techniques. It aims to support real estate market intelligence through buyer profiling, purchasing behaviour analysis, geographic insights, and customer segmentation.

## Project Objectives
- Analyze real estate buyer demographics and purchasing patterns.
- Understand buyer preferences and investment behaviour.
- Perform geographic analysis of buyers.
- Apply K-Means and Hierarchical Clustering.
- Build an interactive dashboard to explore buyer segments and insights.

## Technologies Used
- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Machine Learning:** Scikit-learn
- **Dashboard:** Streamlit
- **Development Environment:** VS Code

## Project Workflow
1. Data Collection and Understanding
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Buyer-Level Dataset Preparation
5. Feature Engineering and Encoding
6. Feature Scaling
7. K-Means Clustering
8. Hierarchical Clustering
9. Buyer Segmentation and Profiling
10. Interactive Dashboard Development

## Machine Learning Models

### K-Means Clustering
- Applied K-Means clustering to identify buyer segments.
- Evaluated different cluster counts using the Silhouette Score.
- Final model used 4 clusters.
- Silhouette Score: **0.0903**

### Hierarchical Clustering
- Applied hierarchical clustering to explore buyer similarities.
- Evaluated the clustering result using the Silhouette Score.
- Silhouette Score: **0.2359**

*Note: The clustering results are exploratory. The scores indicate modest separation between buyer groups and should not be interpreted as predictive accuracy.*

## Dashboard Features
- Buyer overview and key performance indicators
- Buyer behaviour analysis
- Geographic distribution analysis
- Buyer segment profiling
- Model comparison and clustering insights
- Interactive filters and visualizations

## Dataset Summary
- Client records: 2,000
- Property records: 10,000
- Sold property records: 7,305
- Final buyer-level dataset: 2,000 records

## Project Structure
```text
Real_Estate_Buyer_Segmentation/
│
├── Analysis/
├── Data_Cleaning/
├── Dataset/
├── Machine_Learning/
├── Dashboard/
│   └── app.py
├── Report/
│
├── requirements.txt
├── .gitignore
└── README.md

## How to Run the Project

1. Clone the repository:
   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder:
   ```bash
   cd Real_Estate_Buyer_Segmentation
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit dashboard:
   ```bash
   python -m streamlit run Dashboard/app.py
   ```

## Conclusion
This project demonstrates how data analytics and unsupervised machine learning can be used to understand real estate buyer behaviour and develop exploratory buyer segments. The interactive dashboard presents the findings in an accessible format to support real estate market intelligence.

## Author
**Bhoomika Mahato**

Data Analyst | Python | SQL | Power BI | Machine Learning

