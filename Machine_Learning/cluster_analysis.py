import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load Clustered Dataset
buyer_data = pd.read_csv(
    os.path.join(BASE_DIR, "Machine_Learning", "clustered_buyers.csv")
)

# Cluster-wise Numerical Analysis
cluster_profile = buyer_data.groupby("Cluster").agg(
    total_buyers=("client_id", "count"),
    average_age=("age", "mean"),
    average_satisfaction=("satisfaction_score", "mean"),
    average_properties=("total_properties", "mean"),
    average_purchase_value=("total_purchase_value", "mean"),
    average_sale_price=("average_sale_price", "mean"),
    average_property_area=("average_property_area", "mean")
).round(2)

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

print("\nComplete Cluster Profiles:")
print(cluster_profile.to_string())
# Categorical Cluster Analysis

categorical_columns = [
    "client_type",
    "gender",
    "acquisition_purpose",
    "loan_applied",
    "country",
    "referral_channel"
]

for column in categorical_columns:

    print(f"\n\n{column.upper()} - Cluster Wise Distribution")

    print(
        pd.crosstab(
            buyer_data["Cluster"],
            buyer_data[column],
            normalize="index"
        ).round(2) * 100
    )
    # Save Cluster Profiles

cluster_profile.to_csv(
    os.path.join(BASE_DIR, "Machine_Learning", "cluster_profiles.csv")
)

print("\nCluster Profiles Saved Successfully!")