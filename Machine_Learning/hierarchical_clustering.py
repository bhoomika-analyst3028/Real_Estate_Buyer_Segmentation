import pandas as pd
import numpy as np
import os

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import silhouette_score

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load Buyer Dataset
buyer_data = pd.read_csv(
    os.path.join(BASE_DIR, "Analysis", "buyer_level_data.csv")
)

print("Dataset Shape:", buyer_data.shape)
print("\nDataset Loaded Successfully!")
# Feature Selection

features = buyer_data[
    [
        "client_type",
        "age",
        "gender",
        "country",
        "acquisition_purpose",
        "satisfaction_score",
        "loan_applied",
        "referral_channel",
        "total_properties",
        "total_purchase_value",
        "average_sale_price",
        "average_property_area",
        "total_property_area",
        "apartment_count",
        "office_count"
    ]
].copy()

print("\nSelected Features Shape:", features.shape)


# Categorical Encoding

categorical_columns = features.select_dtypes(
    include=["object", "str"]
).columns

encoded_features = pd.get_dummies(
    features,
    columns=categorical_columns,
    dtype=int
)

print("\nEncoded Dataset Shape:", encoded_features.shape)


# Feature Scaling

scaler = StandardScaler()

scaled_features = scaler.fit_transform(encoded_features)

print("\nScaled Dataset Shape:", scaled_features.shape)
# Hierarchical Clustering

hierarchical = AgglomerativeClustering(
    n_clusters=4,
    linkage="ward"
)

hierarchical_labels = hierarchical.fit_predict(scaled_features)

buyer_data["Hierarchical_Cluster"] = hierarchical_labels

print("\nHierarchical Cluster Distribution:")

print(
    buyer_data["Hierarchical_Cluster"]
    .value_counts()
    .sort_index()
)
# Silhouette Score

hierarchical_score = silhouette_score(
    scaled_features,
    hierarchical_labels
)

print("\nHierarchical Clustering Silhouette Score:")
print(round(hierarchical_score, 4))
# Save Hierarchical Cluster Results

buyer_data.to_csv(
    os.path.join(
        BASE_DIR,
        "Machine_Learning",
        "hierarchical_clustered_buyers.csv"
    ),
    index=False
)

print("\nHierarchical Clustered Dataset Saved Successfully!")
# Hierarchical Cluster Profiling

hierarchical_profile = buyer_data.groupby(
    "Hierarchical_Cluster"
).agg(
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

print("\nHierarchical Cluster Profiles:")
print(hierarchical_profile.to_string())
# Hierarchical Categorical Analysis

categorical_columns = [
    "client_type",
    "gender",
    "acquisition_purpose",
    "loan_applied",
    "country",
    "referral_channel"
]

for column in categorical_columns:

    print(f"\n\n{column.upper()} - Hierarchical Cluster Distribution")

    print(
        pd.crosstab(
            buyer_data["Hierarchical_Cluster"],
            buyer_data[column],
            normalize="index"
        ).round(2) * 100
    )
    # Save Hierarchical Cluster Profiles

hierarchical_profile.to_csv(
    os.path.join(
        BASE_DIR,
        "Machine_Learning",
        "hierarchical_cluster_profiles.csv"
    )
)

print("\nHierarchical Cluster Profiles Saved Successfully!")