
import pandas as pd
import numpy as np
import os

# Project folder path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load buyer-level dataset
buyer_data = pd.read_csv(
    os.path.join(BASE_DIR, "Analysis", "buyer_level_data.csv")
)

# Select features for clustering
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

print("Selected Features Shape:", features.shape)
print("\nSelected Features:")
print(features.head())

print("\nMissing Values:")
print(features.isnull().sum())

# Categorical Encoding

categorical_columns = features.select_dtypes(
    include=["object","str"]
).columns

encoded_features = pd.get_dummies(
    features,
    columns=categorical_columns,
    drop_first=False,
    dtype=int
)

print("\nEncoded Dataset Shape:", encoded_features.shape)

print("\nEncoded Features:")
print(encoded_features.head())

print("\nData Types:")
print(encoded_features.dtypes)

# Feature Scaling using StandardScaler

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

scaled_features = scaler.fit_transform(encoded_features)

scaled_data = pd.DataFrame(
    scaled_features,
    columns=encoded_features.columns
)

print("\nScaled Dataset Shape:", scaled_data.shape)

print("\nScaled Features:")
print(scaled_data.head())

print("\nMean of Scaled Features:")
print(scaled_data.mean().round(2))

# Elbow Method

from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

inertia_values = []

K_range = range(2, 11)

for k in K_range:
    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    kmeans.fit(scaled_data)

    inertia_values.append(kmeans.inertia_)

# Plot Elbow Graph
plt.figure(figsize=(8, 5))

plt.plot(
    K_range,
    inertia_values,
    marker="o"
)

plt.title("Elbow Method for Optimal K")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia (WCSS)")

plt.xticks(K_range)
plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Machine_Learning", "elbow_method.png"),
    dpi=300
)

plt.show()
# Silhouette Score

from sklearn.metrics import silhouette_score

silhouette_scores = []

for k in range(2, 11):
    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = kmeans.fit_predict(scaled_data)

    score = silhouette_score(scaled_data, labels)
    silhouette_scores.append(score)

    print(f"K = {k}, Silhouette Score = {score:.4f}")

# Plot Silhouette Scores
plt.figure(figsize=(8, 5))

plt.plot(
    range(2, 11),
    silhouette_scores,
    marker="o"
)

plt.title("Silhouette Score for Optimal K")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Silhouette Score")

plt.xticks(range(2, 11))
plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Machine_Learning", "silhouette_score.png"),
    dpi=300
)

plt.show()
# Compare K = 4 and K = 8

for k in [4, 8]:

    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = kmeans.fit_predict(scaled_data)

    print(f"\nCluster Distribution for K = {k}")

    print(
        pd.Series(labels)
        .value_counts()
        .sort_index()
    )
# Final K-Means Model (K = 4)

final_kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

buyer_data["Cluster"] = final_kmeans.fit_predict(
    scaled_data
)

print("\nFinal Cluster Distribution:")
print(buyer_data["Cluster"].value_counts().sort_index())

# Save Clustered Dataset

buyer_data.to_csv(
    os.path.join(BASE_DIR, "Machine_Learning", "clustered_buyers.csv"),
    index=False
)

print("\nClustered Buyer Dataset Saved Successfully!")