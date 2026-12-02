# P37: K-Means Clustering Algorithm for Grouping Similar Data Points

import numpy as np
from sklearn.cluster import KMeans

# Sample 2D data points
data = np.array([
    [1.0, 2.0], [1.5, 1.8], [1.2, 2.2],
    [8.0, 8.0], [8.5, 8.2], [9.0, 7.8],
    [1.0, 9.0], [1.5, 8.5], [1.2, 9.2]
])

# Initialize and fit K-Means with 3 clusters
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
kmeans.fit(data)

print("Cluster Centers:")
for idx, center in enumerate(kmeans.cluster_centers_):
    print(f"  Cluster {idx}: ({center[0]:.2f}, {center[1]:.2f})")

print("\nData Point Assignments:")
for point, label in zip(data, kmeans.labels_):
    print(f"  Point {point} -> Cluster {label}")
