# Machine Learning Based Buyer Segmentation and Investment Profiling for Real Estate Market Intelligence

## 🚀 Project Links

| Resource | Link |
|---|---|
| **Live Streamlit Dashboard** | [Open Live Dashboard](https://realestatebuyersegmentation-8y4fzccknpe7jtkjdtgpfe.streamlit.app/) |
| **Research Paper (PDF)** | [View Complete Research Paper](https://drive.google.com/file/d/1IZ1nBZKYCUI5kYV8-_tYSwskJrSwRqhG/view?usp=sharing) |
| **GitHub Repository** | [View Source Code](https://github.com/bhoomika-analyst3028/Real_Estate_Buyer_Segmentation) |

---

## 📌 Project Overview

This project focuses on analyzing real estate buyer behaviour and identifying meaningful customer segments using machine learning techniques. It aims to support real estate market intelligence through buyer profiling, purchasing behaviour analysis, geographic insights, and customer segmentation.

The project uses data analytics and unsupervised machine learning techniques to understand buyer characteristics, purchasing patterns, and investment preferences. An interactive Streamlit dashboard is developed to present the analytical findings and explore buyer segments.

## 🎯 Project Objectives

- Analyze real estate buyer demographics and purchasing patterns.
- Understand buyer preferences and investment behaviour.
- Perform geographic analysis of buyers.
- Apply K-Means and Hierarchical Clustering.
- Identify and profile meaningful buyer segments.
- Develop an interactive dashboard to explore buyer insights.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn, Plotly
- **Machine Learning:** Scikit-learn
- **Dashboard Development:** Streamlit
- **Development Environment:** VS Code
- **Version Control:** Git and GitHub

## 🔄 Project Workflow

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

## 🤖 Machine Learning Models

### 1. K-Means Clustering

- Applied K-Means clustering to identify buyer segments.
- Evaluated different cluster counts using the Silhouette Score.
- Final model used 4 clusters.
- **Silhouette Score: 0.0903**

### 2. Hierarchical Clustering

- Applied Hierarchical Clustering to explore buyer similarities.
- Evaluated clustering performance using the Silhouette Score.
- **Silhouette Score: 0.2359**

**Note:** The clustering results are exploratory. The scores indicate modest separation between buyer groups and should not be interpreted as predictive accuracy.

## 📊 Dashboard Features

The interactive Streamlit dashboard includes:

- Buyer overview and key performance indicators.
- Buyer behaviour analysis.
- Geographic distribution analysis.
- Buyer segment profiling.
- Model comparison and clustering insights.
- Interactive filters and visualizations.

### Dashboard Sections

1. Overview
2. Buyer Behaviour
3. Geography
4. Buyer Segments
5. Model Lab

## 📁 Dataset Summary

| Dataset Description | Records |
|---|---:|
| Client Records | 2,000 |
| Property Records | 10,000 |
| Sold Property Records | 7,305 |
| Final Buyer-Level Dataset | 2,000 |

## 📂 Project Structure

```text
Real_Estate_Buyer_Segmentation/
│
├── Analysis/
│
├── Data_Cleaning/
│
├── Dataset/
│
├── Machine_Learning/
│
├── Dashboard/
│   └── app.py
│
├── Report/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 💻 How to Run the Project Locally

### Step 1: Clone the Repository

```bash
git clone https://github.com/bhoomika-analyst3028/Real_Estate_Buyer_Segmentation.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Real_Estate_Buyer_Segmentation
```

### Step 3: Install Required Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Dashboard

```bash
python -m streamlit run Dashboard/app.py
```

The dashboard will open in your local web browser.

## 💡 Key Project Outcomes

- Analyzed 2,000 client records and 10,000 property records.
- Prepared a buyer-level dataset for segmentation.
- Explored buyer characteristics and purchasing behaviour.
- Applied K-Means and Hierarchical Clustering.
- Developed an interactive dashboard for buyer analysis.
- Presented analytical findings through a research paper.

## ⚠️ Limitations

- Clustering results depend on the selected features and preprocessing techniques.
- The Silhouette Scores indicate limited separation between some buyer groups.
- The analysis is exploratory and does not establish future property market performance.
- Results are based on the available dataset and may not represent the entire real estate market.

## 📝 Conclusion

This project demonstrates how data analytics and unsupervised machine learning can be used to understand real estate buyer behaviour and develop exploratory buyer segments.

By combining data preprocessing, exploratory data analysis, geographic insights, clustering techniques, and an interactive Streamlit dashboard, the project provides an analytical approach to real estate market intelligence and buyer profiling.

## 👩‍💻 Author

**Bhoomika Mahato**

B.Tech Computer Science and Engineering

**Data Analyst | Python | SQL | Excel | Power BI | Machine Learning**

---

## 🔗 Important Links

- **Live Dashboard:** https://realestatebuyersegmentation-8y4fzccknpe7jtkjdtgpfe.streamlit.app/
- **Research Paper:** https://drive.google.com/file/d/1IZ1nBZKYCUI5kYV8-_tYSwskJrSwRqhG/view?usp=sharing
- **GitHub:** https://github.com/bhoomika-analyst3028/Real_Estate_Buyer_Segmentation